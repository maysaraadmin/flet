from typing import Any, Callable, Optional, TypeVar, Union

T = TypeVar('T')

class Page:
    title: str
    vertical_alignment: Any
    horizontal_alignment: Any
    
    def __init__(self) -> None: ...
    def add(self, *controls: Any) -> None: ...
    def update(self) -> None: ...

class Control:
    value: Optional[str]
    error_text: Optional[str]
    
    def update(self) -> None: ...

class TextField(Control):
    def __init__(
        self,
        value: str = ...,
        text_align: Any = ...,
        width: Optional[int] = ...,
        on_change: Optional[Callable[[ControlEvent], None]] = ...,
        input_filter: Optional[Any] = ...,
    ) -> None: ...

class ControlEvent:
    control: Control

class Column:
    def __init__(
        self,
        controls: list[Any],
        horizontal_alignment: Any = ...,
    ) -> None: ...

class Row:
    def __init__(
        self,
        controls: list[Any],
        alignment: Any = ...,
    ) -> None: ...

class ElevatedButton(Control):
    def __init__(
        self,
        text: str,
        on_click: Optional[Callable[[Any], None]] = ...,
        width: Optional[int] = ...,
        height: Optional[int] = ...,
    ) -> None: ...

class MainAxisAlignment:
    CENTER: Any

class CrossAxisAlignment:
    CENTER: Any

class TextAlign:
    RIGHT: Any

class NumbersOnlyInputFilter:
    def __init__(self) -> None: ...

def app(
    target: Callable[[Page], None],
) -> None: ...
