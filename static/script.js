// ========================================================================
// script.js
// Chatbot Cerita Rakyat Riau
// ========================================================================

// Endpoint API
const API_URL = "/chat";


// ========================================================================
// Menambahkan pesan ke chat
// ========================================================================

function addMessage(text, type) {

    const chatBox = document.getElementById("chat-box");

    const div = document.createElement("div");

    div.className = type;

    div.innerText = text;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;

}


// ========================================================================
// Mengirim pertanyaan
// ========================================================================

async function sendMessage() {

    const input = document.getElementById("user-input");

    const question = input.value.trim();

    if (question === "") {
        return;
    }

    addMessage(question, "user-message");

    input.value = "";

    input.focus();

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                query: question

            })

        });

        if (!response.ok) {

            throw new Error("HTTP Error");

        }

        const data = await response.json();

        addMessage(

            data.answer,

            "bot-message"

        );

    }

    catch (error) {

        console.error(error);

        addMessage(

            "Maaf, terjadi kesalahan saat menghubungi server.",

            "bot-message"

        );

    }

}


// ========================================================================
// Tombol Enter
// ========================================================================

document.addEventListener("DOMContentLoaded", () => {

    const input = document.getElementById("user-input");

    input.addEventListener("keydown", function (event) {

        if (event.key === "Enter") {

            event.preventDefault();

            sendMessage();

        }

    });

});