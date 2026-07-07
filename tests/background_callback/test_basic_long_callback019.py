from tests.background_callback.utils import setup_background_callback_app


def test_lcbc019_long_callback_set_props_updates_before_completion(dash_duo, manager):
    with setup_background_callback_app(manager, "app_set_props") as app:
        dash_duo.start_server(app)

        dash_duo.driver.execute_script(
            """
            window.status_updates = [];
            const target = document.getElementById('status');
            const observer = new MutationObserver(() => {
                window.status_updates.push(target.textContent);
            });
            observer.observe(target, {
                childList: true,
                subtree: true,
                characterData: true,
            });
            """
        )

        dash_duo.find_element("#start").click()

        dash_duo.wait_for_text_to_equal("#status", "updated", timeout=20)
        dash_duo.wait_for_text_to_equal("#output", "finished", timeout=35)

        updates = dash_duo.driver.execute_script("return window.status_updates")
        assert updates == ["updated"]
