"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config
from reflex_sample_app.football_agent import runPrompt
import json
import asyncio


class State(rx.State):
    """The app state."""
    imageSrc: str = ""
    text: str = "Result will come here"
    loading: bool = False
    inputText: str

    @rx.event
    def changeText(self, value: str):
        self.inputText = value

    @rx.event
    async def callAgent(self):
        print("INPUT_TEXT", self.inputText)
        self.loading = True
        print("LOADING", self.loading)
        jsonStr = await runPrompt(self.inputText)
        self.loading = False
        print("JSON_STR", jsonStr)
        jsonData = json.loads(jsonStr)
        self.imageSrc = jsonData["imageUrl"]
        self.text = jsonData["fullName"]


def index() -> rx.Component:
    # Welcome Page (Index)

    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.center(
            rx.vstack(
                rx.image(src=State.imageSrc),
                rx.heading(State.text),
                rx.text_area(
                    placeholder="Type your text here",
                    id="t1",
                    on_change=State.changeText
                ),
                rx.cond(
                    State.loading,
                    rx.button(rx.spinner(loading=True), disabled=True),
                    rx.button("Ask", on_click=State.callAgent,
                              variant='solid', color_scheme='green', size='2')
                )
            )
        ),
    )


app = rx.App()
app.add_page(index)
