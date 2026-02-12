import matplotlib.pyplot as plt
from matplotlib.patches import Circle

def create_venn_diagram():
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_aspect('equal')
    ax.axis('off')
    
    ax.set_facecolor('#e6e6e6')
    fig.patch.set_facecolor('#e6e6e6')

    c1 = Circle((0.35, 0.6), 0.3, fill=False, edgecolor='black', linewidth=4)
    c2 = Circle((0.65, 0.6), 0.3, fill=False, edgecolor='black', linewidth=4)
    c3 = Circle((0.5, 0.35), 0.3, fill=False, edgecolor='black', linewidth=4)

    ax.add_patch(c1)
    ax.add_patch(c2)
    ax.add_patch(c3)

    text_kwargs = {
        'fontsize': 24,
        'fontfamily': 'serif',
        'ha': 'center',
        'va': 'center',
        'color': 'black'
    }

    ax.text(0.2, 0.75, r'$\Theta$', **text_kwargs)
    ax.text(0.3, 0.75, r'$\Xi$', **text_kwargs)
    ax.text(0.15, 0.65, r'$\Sigma$', **text_kwargs)
    ax.text(0.3, 0.6, r'$\Omega$', **text_kwargs)
    ax.text(0.23, 0.53, r'$\Psi$', **text_kwargs)
    ax.text(0.15, 0.5, r'$\Delta$', **text_kwargs)
    ax.text(0.18, 0.4, r'$\Lambda$', **{**text_kwargs, 'color': 'blue'})

    ax.text(0.68, 0.78, 'J', **text_kwargs)
    ax.text(0.78, 0.8, 'G', **text_kwargs)
    ax.text(0.7, 0.68, 'S', **text_kwargs)
    ax.text(0.8, 0.72, 'Q', **text_kwargs)
    ax.text(0.85, 0.72, 'D', **text_kwargs)
    ax.text(0.75, 0.6, 'U', **text_kwargs)
    ax.text(0.82, 0.6, 'V', **text_kwargs)
    ax.text(0.89, 0.6, 'W', **text_kwargs)
    ax.text(0.82, 0.52, 'F', **text_kwargs)
    ax.text(0.89, 0.52, 'L', **text_kwargs)
    ax.text(0.7, 0.45, 'C', **text_kwargs)
    ax.text(0.85, 0.45, 'R', **text_kwargs)
    ax.text(0.3, 0.25, 'Д', **text_kwargs)
    ax.text(0.36, 0.27, 'З', **text_kwargs)
    ax.text(0.46, 0.28, 'Э', **text_kwargs)
    ax.text(0.52, 0.28, 'Ё', **text_kwargs)
    ax.text(0.67, 0.26, 'Ю', **text_kwargs)
    ax.text(0.75, 0.28, 'Я', **text_kwargs)
    ax.text(0.44, 0.22, 'И', **text_kwargs)
    ax.text(0.49, 0.22, 'Й', **text_kwargs)
    ax.text(0.58, 0.22, 'Ж', **text_kwargs)
    ax.text(0.68, 0.20, 'Ы', **text_kwargs)
    ax.text(0.42, 0.08, 'Ч', **text_kwargs)
    ax.text(0.48, 0.08, 'У', **{**text_kwargs, 'color': 'red'})
    ax.text(0.54, 0.08, 'Ъ', **text_kwargs)
    ax.text(0.58, 0.08, 'Ь', **text_kwargs)
    ax.text(0.58, 0.28, 'K', **{**text_kwargs, 'color': 'green'})

    ax.text(0.4, 0.82, r'$\Upsilon$', **{**text_kwargs, 'color': 'red'})
    ax.text(0.6, 0.82, 'Y', **{**text_kwargs, 'color': 'red'})
    ax.text(0.5, 0.77, 'I', **text_kwargs)
    ax.text(0.42, 0.68, 'N', **text_kwargs)
    ax.text(0.58, 0.68, 'Z', **text_kwargs)

    ax.text(0.3, 0.48, r'$\Phi$', **text_kwargs)
    ax.text(0.26, 0.4, r'$\Pi$', **text_kwargs)
    ax.text(0.38, 0.38, r'$\Gamma$', **text_kwargs)

    ax.text(0.4, 0.58, 'O', **text_kwargs)
    ax.text(0.5, 0.59, 'M', **text_kwargs)
    ax.text(0.6, 0.58, 'T', **text_kwargs)
    
    ax.text(0.43, 0.52, 'A', **text_kwargs)
    ax.text(0.5, 0.52, 'X', **text_kwargs)
    ax.text(0.57, 0.52, 'H', **text_kwargs)
    
    ax.text(0.45, 0.45, 'B', **text_kwargs)
    ax.text(0.55, 0.45, 'P', **text_kwargs)
    ax.text(0.5, 0.38, 'E', **text_kwargs)

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    plt.savefig('venn_diagram.png', bbox_inches='tight', dpi=300)
    plt.show()

create_venn_diagram()
