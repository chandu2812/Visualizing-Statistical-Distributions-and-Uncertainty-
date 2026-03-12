import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


def interactive_histogram(data):

    fig, ax = plt.subplots()

    plt.subplots_adjust(bottom=0.25)

    bins = 30

    ax.hist(data, bins=bins)

    slider_ax = plt.axes([0.2, 0.1, 0.65, 0.03])

    slider = Slider(slider_ax, "Bins", 5, 100, valinit=bins)

    def update(val):

        ax.clear()

        ax.hist(data, bins=int(slider.val))

        ax.set_title("Interactive Histogram")

        plt.draw()

    slider.on_changed(update)

    plt.show()