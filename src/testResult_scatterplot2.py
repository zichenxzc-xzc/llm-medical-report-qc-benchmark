# A scatterplot with dot size representing a third variable and dot darkness representing a fourth variable
import matplotlib.pyplot as plt
import numpy as np

models = ['qwen3:32b', 'gemma3:27b', 'deepseek-r1:70b', 'deepseek-r1:32b', 'qwen-plus', 'gpt-4o', 'gpt-5.5', 'gemini-3.5-flash', 'gemini-3.1-pro-preview', 
          'gemma4:31b', 'glm-4.7-flash:q4_K_M (19GB)', 'glm-4.7-flash:q8_0 (31GB)', 'baichuan-M2']
precision = [79.48, 67.37, 79.50, 84.36, 66.63, 81.07, 95.55, 99.33, 92.91, 
             97.5, 97.5, 100, 93.33]  
recall = [66.28, 52.00, 43.50, 53.94, 70.89, 66.39, 79.17, 76.67, 82.61, 
          76, 70.67, 63.33, 69.83] 
time = [34.16, 5.03, 25.68, 12.77, 16.74, 7.84, 11.12, 10.37, 20.84, 
        35.39, 43.80, 51.74, 78.43]     
redundancy = [5.67, 3.87, 1.11, 2.08, 9.67, 1.92, 3.31, 0.67, 1.5, 
              2.5, 0, 0, 0]

plt.figure(figsize=(12,10))

#plot each dot individually to customize borders
for i, (prec, rec, t, red) in enumerate(zip(precision, recall, time, redundancy)):
    dot_size = red * 220 + 200 if red == 0 else red * 220    #python sees list*int as list repetition: s=time*10 would be repeat this list 10 times
                        #minimum size 50 for zero redundancy
    marker = '^' if red == 0 else 'o'   #use triangle marker for 0 redundancy, circle dots otherwise
    plt.scatter(prec, rec,
                c=[t],
                s=dot_size,
                alpha=0.6,
                cmap='RdYlBu',  #viridis has tiny contrast around 10-20, coolwarm
                edgecolor='black',
                linewidth=1.5,  #thick to see dashes
                marker=marker,
                vmin=min(time), #set min for consistent color mapping
                vmax=max(time)) #set max for consistent color mapping

#custom offsets for specific labels that overlap
custom_offsets = {
    'qwen3:32b':(-30, 20),  #left and up
    'gpt-4o': (10, -15),  #right and down
    'gemini-3.5-flash': (-20, 10),  #left and down
    'gpt-5.5': (10, 10),
    'gemini-3.1-pro-preview': (10, 10),
    'gemma4:31b': (-40,-25),
    'glm-4.7-flash:q4_K_M (19GB)': (-80, 10),
    'glm-4.7-flash:q8_0 (31GB)': (-140, -20),
    'baichuan-M2': (-20,-20)
}
#add labels for each dot
for i, name in enumerate(models):
    if name in custom_offsets:
        offset = custom_offsets[name]
    else:
        offset = (20, 12)    #default offset of name labels

    plt.annotate(name,
                 (precision[i], recall[i]),
                 xytext=offset, #position where text will be placed
                 textcoords='offset points',    #specifies how to interpret xytext coordinates
                 fontsize=13,
                 alpha=0.8)
                 #bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.7))
    
#add colorbar for the fourth variable (darkness)
sm = plt.cm.ScalarMappable(cmap='RdYlBu', norm=plt.Normalize(vmin=min(time), vmax=max(time)))
sm.set_array([])
cbar = plt.colorbar(sm, ax=plt.gca())   #ax tells matplotlib which axes to steal space from for the colorbar. Since we're plotting individual dots, mappable isn't automatically associated with axes
cbar.set_label('Time (seconds)', fontsize=12)

plt.title('Model Performance Comparison', fontsize=16)
plt.xlabel('Precision (%)', fontsize=14)
plt.ylabel('Recall (%)', fontsize=14)

#create legend for dot sizes: get min, mid, max redundancy values
minR = min(redundancy[:10]) #only the first 10 elements, so ignore two 0s
maxR = max(redundancy)
midR = (minR + maxR)/2

#Regular legend entries (circular dots) for non-zero values
for sampleR in [minR, midR, maxR]:
    if sampleR > 0:
        plt.scatter([], [], c='black', alpha=0.8, s=sampleR, marker = 'o', label=f'{sampleR:.2f}')

#Special entry for zero redundancy (triangle markers)
plt.scatter([], [], c='black', alpha=0.8, s=20, marker='^', label='0')

size_legend = plt.legend(loc='lower right', title='Redundancy (%)', title_fontsize=11, fontsize=9)

plt.grid(True, alpha=0.3)

#add notes
note_text = ("Note: GPT-5.5 and Gemini-3.1-pro-preview were accessed directly via their web chat interfaces, "
             "not programmatically through an API. All other models were called via an API.")
plt.figtext(0.5, 0.015, note_text, wrap=True, ha='center', fontsize=11, style='italic')
    #0.5: x position, 50% across the figure (0=far left, 0.5=center, 1=far right)
    #0.015: y position, 1% up from the bottom of the figure (0=bottom edge, 1=top edge)
    #wrap=True: automatically wraps long text to the next line instead of running off the edge
    #ha='center': centers the text horizontally around the x coordinate (0.5)

plt.tight_layout(rect=[0, 0.05, 1, 1])  #reserve bottom 5% for the note
    #0: left, plot starts at the far left of the figure
    #0.05: bottom, plot starts 5% up from the bottom edge
    #1: right, plot extends to the far right edge, 1=100% across
    #1: top, plot extends to the top edge
plt.show()