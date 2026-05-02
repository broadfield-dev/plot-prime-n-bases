import numpy as np
import matplotlib.pyplot as plt
from sympy import primerange  # fast prime generator

def plot_prime_spiral(max_p=100000, bases_to_overlay=None):
    """
    Plots the classic (r=p, θ=p radians) prime spiral.
    Optionally overlays filtered subsets inspired by different bases.
    """
    primes = np.array(list(primerange(2, max_p + 1)), dtype=float)
    
    fig = plt.figure(figsize=(12, 12), facecolor='black')
    ax = fig.add_subplot(111, projection='polar', facecolor='black')
    
    # Main spiral: all primes at (r=p, θ=p)
    ax.scatter(primes, primes, s=0.8, color='gold', alpha=0.9, label='All primes (r=p, θ=p)')
    
    # Optional overlays: subsets filtered by residue classes mod base
    # (this mimics how different bases "select" different rays)
    if bases_to_overlay:
        colors = ['cyan', 'magenta', 'lime', 'orange', 'white']
        for i, base in enumerate(bases_to_overlay):
            # Example: only primes in residues coprime to base (skip multiples of base's factors)
            # For illustration, take one representative residue per base
            residue = 1  # or cycle through phi(base) classes
            mask = (primes % base == residue) & (primes > base)
            if len(primes[mask]) > 0:
                ax.scatter(primes[mask], primes[mask],
                           s=1.2, color=colors[i % len(colors)], alpha=0.7,
                           label=f'Base {base} example (≡{residue} mod {base})')
    
    #ax.set_ylim(0, max_p * 1.05)  # zoom limit
    ax.grid(False)                # clean look
    ax.set_yticklabels([])        # hide radial ticks
    ax.set_xticklabels([])        # hide angle labels
    ax.set_title(f"Prime Spiral (r = p, θ = p radians) up to ~{max_p:,}", color='white', fontsize=14)
    
    if bases_to_overlay:
        ax.legend(loc='lower right', fontsize=10, framealpha=0.8)
    
    plt.tight_layout()
    plt.show()


# With overlays for "different number systems" (bases 10, 12, etc.)
plot_prime_spiral(max_p=20000, bases_to_overlay=[2,8,12,16,60])
