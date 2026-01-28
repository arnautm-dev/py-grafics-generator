import matplotlib.pyplot as plt


def create_plot(df, plot_type):
    fig, ax = plt.subplots()

    if plot_type == "line":
        ax.plot(df["Data"], df["Valor"], marker="o")
    elif plot_type == "bar":
        ax.bar(df["Data"], df["Valor"])
    else:
        raise ValueError("Tipus de gràfic desconegut")

    ax.set_title("Gràfic de dades")
    ax.set_xlabel("Data")
    ax.set_ylabel("Valor")
    fig.autofmt_xdate()

    return fig
