const API_URL = "http://127.0.0.1:5000/chat";



function addMessage(text, type){


    const chatBox = document.getElementById(
        "chat-box"
    );


    const div = document.createElement(
        "div"
    );


    div.className = type;


    div.innerText = text;


    chatBox.appendChild(div);



    chatBox.scrollTop = chatBox.scrollHeight;


}




async function sendMessage(){


    const input = document.getElementById(
        "user-input"
    );


    const question = input.value.trim();



    if(question === ""){

        return;

    }



    addMessage(
        question,
        "user-message"
    );



    input.value = "";



    try{


        const response = await fetch(

            API_URL,

            {

                method:"POST",

                headers:{

                    "Content-Type":"application/json"

                },

                body:JSON.stringify({

                    query:question

                })

            }

        );



        const data = await response.json();



        addMessage(

            data.answer,

            "bot-message"

        );


    }


    catch(error){


        addMessage(

            "Gagal terhubung ke server chatbot.",

            "bot-message"

        );


        console.log(error);


    }


}