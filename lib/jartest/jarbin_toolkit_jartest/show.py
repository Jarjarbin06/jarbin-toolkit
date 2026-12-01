#############################
###                       ###
###     Jarbin-ToolKit    ###
###        JarTest        ###
###    ----show.py----    ###
###                       ###
###=======================###
### by JARJARBIN's STUDIO ###
#############################


from __future__ import annotations

import inspect

from jarbin_toolkit_console import Console, ANSI, Text, ColorRGB, Animation
from jarbin_toolkit_error import BaseJError


class MetaShow(type):


    def __call__(
            cls,
            *values: str
        ) -> None:
        Show._print(*values, end="\n")


class MetaLog(type):

    def __call__(
            cls,
            title: str,
            msg: str
        ) -> None:
        Show.Log.info(title, msg)


class MetaSection(type):


    def __call__(
            cls,
            title: str
        ) -> None:
        width = 108

        line = (
            f"--- {Show._C["RESET"] + Show._C["TITLE"] + title + Show._C["RESET"] + Show._C["DIM"]} "
            .center(width, "-")
        )

        Show._print(
            Show._C["RESET"]
            + Show._C["DIM"]
            + line
            + Show._C["RESET"],
            end="\n"
        )


class MetaRequest(type):

    def __call__(
            cls,
            method: str,
            url: str,
            *,
            params: object | None = None,
            headers: object | None = None,
            body: object | None = None
    ) -> None:

        Show._print(
            Show._C["TYPE"]
            + "REQUEST"
            + Show._C["RESET"],
            end="\n"
        )

        Show._print(
            Show._C["KEY"]
            + "Method"
            + Show._C["RESET"]
            + "  │ "
            + Show._C["VALUE"]
            + method.upper()
            + Show._C["RESET"],
            end="\n"
        )

        Show._print(
            Show._C["KEY"]
            + "URL"
            + Show._C["RESET"]
            + "     │ "
            + Show._C["VALUE"]
            + url
            + Show._C["RESET"],
            end="\n"
        )

        if params is not None:
            Show._print(
                Show._C["KEY"]
                + "Params"
                + Show._C["RESET"]
                + "  │ ",
                params
            )

        if headers is not None:
            Show._print(
                Show._C["KEY"]
                + "Headers"
                + Show._C["RESET"]
                + " │ ",
                headers
            )

        if body is not None:
            Show._print(
                Show._C["KEY"]
                + "Body"
                + Show._C["RESET"]
                + "    │ ",
                body
            )

        Show._print(
            end="\n"
        )


class MetaResponse(type):

    def __call__(
            cls,
            response: object,
            *,
            body: bool = True,
            headers: bool = False
    ) -> None:

        Show._print(
            Show._C["TYPE"]
            + "RESPONSE"
            + Show._C["RESET"],
            end="\n"
        )

        status_code = getattr(
            response,
            "status_code",
            None
        )

        elapsed = getattr(
            response,
            "elapsed",
            None
        )

        url = getattr(
            response,
            "url",
            None
        )

        status_color = (
            Show._C["SUCCESS"]
            if status_code is not None
                and 200 <= status_code < 400
            else Show._C["ERROR"]
        )

        Show._print(
            Show._C["KEY"]
            + "Status"
            + Show._C["RESET"]
            + "  │ "
            + status_color
            + str(status_code)
            + Show._C["RESET"],
            end="\n"
        )

        if url is not None:
            Show._print(
                Show._C["KEY"]
                + "URL"
                + Show._C["RESET"]
                + "     │ "
                + Show._C["VALUE"]
                + str(url)
                + Show._C["RESET"],
                end="\n"
            )

        if elapsed is not None:
            Show._print(
                Show._C["KEY"]
                + "Elapsed"
                + Show._C["RESET"]
                + " │ "
                + Show._C["VALUE"]
                + str(elapsed)
                + Show._C["RESET"],
                end="\n"
            )

        if headers:
            response_headers = getattr(
                response,
                "headers",
                None
            )

            if response_headers is not None:
                Show._print(
                    Show._C["KEY"]
                    + "Headers"
                    + Show._C["RESET"]
                    + " │ ",
                    dict(response_headers)
                )

        if body:
            try:
                content = response.json()
            except Exception:
                content = getattr(
                    response,
                    "text",
                    ""
                )

            Show._print(
                Show._C["KEY"]
                + "Body"
                + Show._C["RESET"]
                + "    │ ",
                content
            )


class MetaException(type):


    def __call__(
            cls,
            exception: BaseException | BaseJError
        ) -> None:
        Show._print(
            Show._C["ERROR"]
            + "EXCEPTION"
            + Show._C["RESET"],
            end="\n"
        )

        Show._print(
            Show._C["KEY"]
            + "Type"
            + Show._C["RESET"]
            + " │ "
            + Show._C["TYPE"]
            + type(exception).__name__
            + Show._C["RESET"],
            end="\n"
        )

        Show._print(
            Show._C["KEY"]
            + "Message"
            + Show._C["RESET"]
            + " │ "
            + exception.message if isinstance(exception, BaseJError) else str(exception),
            end="\n"
        )


class MetaTable(type):

    def __call__(
            cls,
            headers: list[object] | tuple[object, ...],
            rows: list[list[object] | tuple[object, ...]]
        ) -> None:

        if not headers:
            return

        columns = len(headers)

        normalized_rows = [
            list(row[:columns])
            for row in rows
        ]

        widths = [
            len(str(headers[index]))
            for index in range(columns)
        ]

        for row in normalized_rows:
            for index, value in enumerate(row):
                widths[index] = max(
                    widths[index],
                    len(str(value))
                )

        separator = (
                Show._C["DIM"]
                + "├"
                + "┼".join(
            "─" * (width + 2)
            for width in widths
        )
                + "┤"
                + Show._C["RESET"]
        )

        header = (
                Show._C["KEY"]
                + "│ "
                + " │ ".join(
            str(value).ljust(width)
            for value, width
            in zip(headers, widths)
        )
                + " │"
                + Show._C["RESET"]
        )

        Show._print(
            header,
            end="\n"
        )
        Show._print(
            separator,
            end="\n"
        )

        for row in normalized_rows:

            values = []

            for index, width in enumerate(widths):
                value = (
                    row[index]
                    if index < len(row)
                    else ""
                )

                values.append(
                    str(value).ljust(width)
                )

            Show._print(
                Show._C["VALUE"]
                + "│ "
                + " │ ".join(values)
                + " │"
                + Show._C["RESET"],
                end="\n"
            )

        Show._print(
            "",
            end="\n"
        )


class MetaAssertion(type):

    def __call__(
            cls,
            result
        ) -> None:

        Show._print(
            Show._C["ERROR"]
            + "ASSERTION"
            + Show._C["RESET"],
            end="\n"
        )

        Show._print(
            Show._C["KEY"]
            + "Fail"
            + Show._C["RESET"]
            + "      │ "
            + Show._C["ERROR"]
            + result.name
            + Show._C["RESET"],
            end="\n"
        )

        if result.location is not None:
            location = ANSI.OSC.OSCFileLink.open(result.location[0]) + f"{result.location[0]}, line {result.location[1]}" + ANSI.OSC.OSCFileLink.close()

            Show._print(
                Show._C["KEY"]
                + "Location"
                + Show._C["RESET"]
                + "  │ "
                + location,
                end="\n"
            )

        if result.error_message:

            Show._print(
                Show._C["KEY"]
                + "Message"
                + Show._C["RESET"]
                + "   │ ",
                end=""
            )

            for kind, value in result.error_message:

                color = {
                    "text": Show._C["DIM"],
                    "value": Show._C["VALUE"],
                    "actual": Show._C["ERROR"],
                    "expected": Show._C["SUCCESS"],
                }.get(
                    kind,
                    Show._C["VALUE"]
                )

                value = (
                    repr(str(value))
                    if kind in ("actual", "expected")
                    else str(value)
                )

                Show._print(
                    color
                    + value
                    + Show._C["RESET"],
                    end="",
                    show_start=False
                )

            Show._print(
                end="\n",
                show_start=False
            )

        Show._print(
            "",
            end="\n"
        )


class Show(metaclass=MetaShow):


    _current_test: str | None = None
    _current_test_number: int | None = None
    _printing: bool = False


    _C = {
        "DIM": Text().f_style_faint(reset=False),
        "RESET": Text().f_style_reset() + Text().f_style_faint(reset=False),
        "TITLE": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(255, 160, 0), reset=False),
        "KEY": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(255, 160, 0), reset=False),
        "VALUE": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(0, 255, 255), reset=False),
        "TYPE": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(100, 100, 255), reset=False),
        "SUCCESS": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(100, 255, 100), reset=False),
        "WARNING": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(255, 160, 0), reset=False),
        "ERROR": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(255, 100, 100), reset=False),
        "CRITICAL": Text().f_style_faint(reset=False) + Text().f_color_foreground(ColorRGB(255, 0, 255), reset=False),
    }


    @staticmethod
    def _print(
            *values: object,
            end: str | None = None,
            show_start: bool = True,
            forced: bool = False
        ) -> None:

        if not forced:

            stack = inspect.stack()

            jt_frame = next(
                (
                    frame for frame in stack[1:]
                    if frame.function.startswith("JT_")
                ),
                None
            )

            if jt_frame is None:
                return

            run_frame = next(
                (
                    frame for frame in stack[1:]
                    if frame.function == "_run_test"
                ),
                None
            )

            if run_frame is None:
                return

            test_name = run_frame.frame.f_locals.get("test_name")
            test_obj = run_frame.frame.f_locals.get("test")
            jar_test = run_frame.frame.f_locals.get("self")

            if (
                    test_name is None
                    or test_obj is None
                    or jar_test is None
            ):
                return

            if not test_obj.context.get("output", "show_output", True):
                return

            test_number = test_obj.index

            if Show._current_test != test_name:
                Show._current_test = test_name
                Show._current_test_number = test_number
                Show._printing = True

                width = 112

                title = (
                    f"--- {test_number:03d} --- "
                    f"{test_name.removeprefix('JT_')} --- output ---"
                )

                Console.Console.print(
                    "\n",
                    Show._C["TITLE"],
                    title.center(width, "-"),
                    separator=""
                )

        if end is None:
            end = Show._C["DIM"] + "│ \n" + Show._C["RESET"]

        def _format(value: object, indent: int = 0) -> list[str]:

            prefix = " " * indent

            if isinstance(value, dict):

                if not value:
                    return [
                        prefix + Show._C["DIM"] + "{}" + Show._C["RESET"]
                    ]

                lines = [
                    prefix + Show._C["DIM"] + "{" + Show._C["RESET"]
                ]

                items = list(value.items())

                for index, (key, item) in enumerate(items):

                    item_lines = _format(
                        item,
                        indent + 4
                    )

                    key_line = (
                            " " * (indent + 4)
                            + Show._C["KEY"]
                            + repr(key)
                            + Show._C["RESET"]
                            + ": "
                            + item_lines[0].lstrip()
                    )

                    if len(item_lines) == 1:

                        if index < len(items) - 1:
                            key_line += ","

                        lines.append(key_line)

                    else:

                        lines.append(key_line)
                        lines.extend(item_lines[1:-1])

                        closing = item_lines[-1]

                        if index < len(items) - 1:
                            closing += ","

                        lines.append(closing)

                lines.append(
                    prefix + Show._C["DIM"] + "}" + Show._C["RESET"]
                )

                return lines

            if isinstance(value, (list, tuple)):

                if not value:
                    empty = "[]" if isinstance(value, list) else "()"

                    return [
                        prefix + Show._C["DIM"] + empty + Show._C["RESET"]
                    ]

                opening = "[" if isinstance(value, list) else "("
                closing = "]" if isinstance(value, list) else ")"

                lines = [
                    prefix + Show._C["DIM"] + opening + Show._C["RESET"]
                ]

                for index, item in enumerate(value):

                    item_lines = _format(
                        item,
                        indent + 4
                    )

                    first = item_lines[0].lstrip()

                    line = (
                            " " * (indent + 4)
                            + Show._C["DIM"]
                            + f"{index:03d}"
                            + Show._C["RESET"]
                            + " │ "
                            + first
                    )

                    if len(item_lines) == 1:

                        if index < len(value) - 1:
                            line += ","

                        lines.append(line)

                    else:

                        lines.append(line)
                        lines.extend(item_lines[1:-1])

                        closing_line = item_lines[-1]

                        if index < len(value) - 1:
                            closing_line += ","

                        lines.append(closing_line)

                lines.append(
                    prefix + Show._C["DIM"] + closing + Show._C["RESET"]
                )

                return lines

            return [
                prefix
                + Show._C["VALUE"]
                + str(value)
                + Show._C["RESET"]
            ]

        lines = []

        for value in values:
            if isinstance(value, str):
                for line in value.split("\n"):
                    lines.extend(
                        _format(line)
                    )

            else:
                lines.extend(
                    _format(value)
                )

        Console.Console.print(
            (Show._C["DIM"] + "│ " + Show._C["RESET"] if show_start else "")
            + f"\n{Show._C['DIM']}│ {Show._C['RESET']}".join(lines),
            end=end,
            separator=""
        )


    @staticmethod
    def _close(
        ) -> None:

        from jarbin_toolkit_console import Console

        if not Show._printing:
            return

        Console.Console.print(
            Show._C["TITLE"]
            + "-" * 112,
            separator="",
            end="\n\n"
        )

        Show._current_test = None
        Show._current_test_number = None
        Show._printing = False


    @staticmethod
    def failed_fetch(
            failed: list[tuple[str, str, inspect.Signature | None]]
        ) -> None:

        if failed:
            Show._print("JarTest fetching failures:", end="\n", forced=True)
            Show._print(failed, end="\n", forced=True)

        else:
            Show._print("JarTest successfully fetched tests.", end="\n", forced=True)

        Console.Console.print("\n\n")


    class Log(metaclass=MetaLog):


        @staticmethod
        def debug(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["TYPE"] + "DEBUG"
                + Show._C["RESET"] + "    │ "
                + Show._C["TYPE"] + title
                + Show._C["RESET"] + " │ "
                + Show._C["DIM"] + msg
                + Show._C["RESET"],
                end="\n"
            )


        @staticmethod
        def info(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["VALUE"] + "INFO"
                + Show._C["RESET"] + "     │ "
                + Show._C["VALUE"] + title
                + Show._C["RESET"] + " │ "
                + msg,
                end="\n"
            )


        @staticmethod
        def valid(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["SUCCESS"] + "VALID"
                + Show._C["RESET"] + "    │ "
                + Show._C["SUCCESS"] + title
                + Show._C["RESET"] + " │ "
                + msg,
                end="\n"
            )


        @staticmethod
        def warning(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["WARNING"] + "WARNING"
                + Show._C["RESET"] + "  │ "
                + Show._C["WARNING"] + title
                + Show._C["RESET"] + " │ "
                + msg,
                end="\n"
            )


        @staticmethod
        def error(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["ERROR"] + "ERROR"
                + Show._C["RESET"] + "    │ "
                + Show._C["ERROR"] + title
                + Show._C["RESET"] + " │ "
                + msg,
                end="\n"
            )


        @staticmethod
        def critical(
                title: str,
                msg: str
            ) -> None:
            Show._print(
                Show._C["CRITICAL"] + "CRITICAL"
                + Show._C["RESET"] + " │ "
                + Show._C["CRITICAL"] + title
                + Show._C["RESET"] + " │ "
                + msg,
                end="\n"
            )


    class Section(metaclass=MetaSection): ...


    class Request(metaclass=MetaRequest): ...


    class Response(metaclass=MetaResponse): ...


    class Exception(metaclass=MetaException): ...


    class Table(metaclass=MetaTable): ...


    class Progress:


        def __init__(
                self,
                length: int,
                *,
                percent_style: str = "mix",
                percent_position: str = "a"
            ) -> None:
            self.bar = Animation.Progress()
            self.renderer = Animation.ProgressRenderer()

            self._started = False

        def update(
                self,
                percent: int
            ) -> None:

            self.bar.set(percent)

            if not self._started:
                self._started = True

                Show._print(
                    Show._C["VALUE"] +
                    self.renderer.render(self.bar)
                )

                return

            Show._print(
                ANSI.Cursor.CursorPosition.previous_line(),
                end=""
            )

            Show._print(
                Show._C["VALUE"] +
                self.renderer.render(self.bar)
            )

        def finish(
                self
            ) -> None:

            self.bar.set(100)

            if self._started:
                Show._print(
                    ANSI.Cursor.CursorPosition.previous_line(),
                    end=""
                )

            Show._print(
                Show._C["SUCCESS"] +
                self.renderer.render(self.bar)
            )

            self._started = False


    class Assertion(metaclass=MetaAssertion): ...
