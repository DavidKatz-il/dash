import time

from dash import Dash, Input, Output, callback, html, set_props

from tests.background_callback.utils import get_background_callback_manager

background_callback_manager = get_background_callback_manager()
handle = background_callback_manager.handle

app = Dash(__name__, background_callback_manager=background_callback_manager)
app.test_lock = lock = background_callback_manager.test_lock

app.layout = html.Div(
    [
        html.Button("start", id="start"),
        html.Div("initial", id="status"),
        html.Div("initial", id="output"),
    ]
)


@callback(
    Output("output", "children"),
    Input("start", "n_clicks"),
    prevent_initial_call=True,
    background=True,
    interval=500,
)
def on_click(_):
    time.sleep(2)
    set_props("status", {"children": "updated"})
    time.sleep(10)
    return "finished"


if __name__ == "__main__":
    app.run(debug=True)
