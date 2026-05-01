from pathlib import Path

import gradio as gr


BASE_DIR = Path(__file__).parent

PLOTS = {
    "Fire Frequency by Month": {
        "file": "fire_frequency_bymonth.png",
        "insight": "This chart shows how fire detections change across months.",
    },
    "Top 10 Countries by Average FRP": {
        "file": "top_10_countries_byavgfrp.png",
        "insight": "This chart compares countries with higher average fire radiative power.",
    },
    "FRP Distribution": {
        "file": "distrubution_of_frp.png",
        "insight": "This histogram shows the distribution of fire intensity values.",
    },
    "Day vs Night Brightness": {
        "file": "average_brightness_daynight.png",
        "insight": "This chart compares average brightness during day and night detections.",
    },
    "Correlation Heatmap": {
        "file": "correlation_heatmap.png",
        "insight": "This heatmap shows relationships between brightness, FRP, and confidence.",
    },
}


def show_plot(plot_name="Fire Frequency by Month"):
    if not plot_name:
        plot_name = "Fire Frequency by Month"

    selected = PLOTS[plot_name]
    image_path = BASE_DIR / selected["file"]

    if not image_path.exists():
        return None, f"Image file not found: {selected['file']}"

    return str(image_path), selected["insight"]


with gr.Blocks(title="Wildfire Pattern Analysis") as demo:
    gr.Markdown("# Wildfire Pattern Analysis")
    gr.Markdown("Select a plot to view the result and short insight.")

    plot_name = gr.Dropdown(
        choices=list(PLOTS.keys()),
        value="Fire Frequency by Month",
        label="Select Analysis",
    )

    image_output = gr.Image(label="Plot", type="filepath")
    insight_output = gr.Textbox(label="Insight", interactive=False)

    plot_name.change(show_plot, inputs=plot_name, outputs=[image_output, insight_output])
    demo.load(
        lambda: show_plot("Fire Frequency by Month"),
        inputs=None,
        outputs=[image_output, insight_output],
    )


if __name__ == "__main__":
    demo.launch(inbrowser=True, allowed_paths=[str(BASE_DIR)])
