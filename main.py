"""
A simple counter application built with Flet.
This app demonstrates a counter with increment and decrement buttons.
"""
import flet as ft
from flet import (
    Page,
    TextField,
    ElevatedButton,
    Column, 
    Row,
    MainAxisAlignment, 
    CrossAxisAlignment,
    TextAlign,
    ControlEvent
)

def main(page: Page) -> None:
    """
    Main function that sets up the Flet application.
    
    Args:
        page: The Flet page instance
    """
    page.title = "Flet Counter Example"
    page.vertical_alignment = MainAxisAlignment.CENTER
    page.horizontal_alignment = CrossAxisAlignment.CENTER

    def validate_input(value: str | None) -> bool:
        if value is None or value == "":
            return False
        try:
            int(value)
            return True
        except (ValueError, TypeError):
            return False

    def update_counter(value: int) -> None:
        current_value = counter_input.value
        if current_value is None:
            current_value = "0"
            
        if validate_input(current_value):
            try:
                new_value = int(current_value) + value
                counter_input.value = str(new_value)
                counter_input.error_text = None
            except (ValueError, TypeError):
                counter_input.error_text = "Please enter a valid number"
        else:
            counter_input.error_text = "Please enter a valid number"
        counter_input.update()

    def minus_click(_) -> None:
        """Decrement the counter by 1."""
        update_counter(-1)

    def plus_click(_) -> None:
        """Increment the counter by 1."""
        update_counter(1)

    def on_change(e: ControlEvent) -> None:
        control = e.control
        value = control.value
        if not validate_input(value) and value != "":
            control.error_text = "Please enter a valid number"
            control.value = "0"
        else:
            control.error_text = None
        page.update()

    counter_input = TextField(
        value="0",
        text_align=TextAlign.RIGHT,
        width=100,
        on_change=on_change,
        input_filter=ft.NumbersOnlyInputFilter(),
    )

    page.add(
        Column(
            [
                Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        ElevatedButton("-", on_click=minus_click, width=50, height=50),
                        counter_input,
                        ElevatedButton("+", on_click=plus_click, width=50, height=50),
                    ],
                )
            ],
            horizontal_alignment=CrossAxisAlignment.CENTER,
        )
    )

if __name__ == "__main__":
    ft.app(target=main)