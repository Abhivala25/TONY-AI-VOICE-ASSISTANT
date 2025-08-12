$(document).ready(function() {

    //display play message
    eel.expose(DisplayMessage)

    function DisplayMessage(message) {
        $(".siri-message").text(message);
        $('.siri-message').textillate('start');
    }

    // Display hood
    eel.expose(ShowHood)

    function ShowHood() {
        console.log("✅ ShowHood() was called");
        $("#Oval").attr("hidden", false);
        $("#SiriWave").attr("hidden", true);
    }


    // eel.expose(senderText)

    // function senderText(message) {
    //     var chatBox = document.getElementById("chat-canvas-body");
    //     if (message.trim() !== "") {
    //         chatBox.innerHTML += `<div class="row justify-content-end mb-4">
    //         <div class = "width-size">
    //         <div class="sender_message">${message}</div>
    //     </div>`;

    //         // Scroll to the bottom of the chat box
    //         chatBox.scrollTop = chatBox.scrollHeight;
    //     }
    // }

    // eel.expose(receiverText)

    // function receiverText(message) {

    //     var chatBox = document.getElementById("chat-canvas-body");
    //     if (message.trim() !== "") {
    //         chatBox.innerHTML += `<div class="row justify-content-start mb-4">
    //         <div class = "width-size">
    //         <div class="receiver_message">${message}</div>
    //         </div>
    //     </div>`;

    //         // Scroll to the bottom of the chat box
    //         chatBox.scrollTop = chatBox.scrollHeight;
    //     }

    // }
    eel.expose(receiverText);

    async function receiverText(message) {
        let chatBox = document.getElementById("chat-canvas-body");

        if (message.trim() !== "") {
            const bubble = document.createElement("div");
            bubble.className = "row justify-content-start mb-4";

            const typingId = "typing-msg-" + Date.now();
            bubble.innerHTML = `
            <div class="width-size">
                <div class="receiver_message">
                    <span id="${typingId}"></span><span class="typing-cursor">|</span>
                </div>
            </div>
        `;
            chatBox.appendChild(bubble);
            chatBox.scrollTop = chatBox.scrollHeight;

            const typingEl = document.getElementById(typingId);
            const cursorEl = bubble.querySelector(".typing-cursor");

            for (let i = 0; i < message.length; i++) {
                if (message[i] === "\n") {
                    typingEl.innerHTML += "<br>";
                } else if (message[i] === " " && typingEl.innerHTML.endsWith("  ")) {
                    typingEl.innerHTML += "&nbsp;";
                } else {
                    typingEl.innerHTML += message[i];
                }

                await new Promise(resolve => setTimeout(resolve, 25));
                chatBox.scrollTop = chatBox.scrollHeight;
            }

            if (cursorEl) cursorEl.remove();

            // ✅ Show Oval and hide SiriWave
            $("#SiriWave").attr("hidden", true);
            $("#Oval").attr("hidden", false);
        }
    }


});