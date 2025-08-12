$(document).ready(function() {

    // 🧠 Expose to Python FIRST
    eel.expose(DisplayMessage);

    function DisplayMessage(message) {
        console.log("Received from Python:", message);

        // Pause textillate and reset it before updating text
        const $msg = $(".siri-message");

        $msg.text(message); // set text

        // Re-initialize animation
        $msg.textillate({
            loop: false,
            in: { effect: "fadeInUp", sync: true },
            out: { effect: "fadeOutUp", sync: true }
        });

        $msg.textillate("start"); // trigger animation
    }

    eel.expose(ShowHood);

    function ShowHood() {
        console.log("✅ ShowHood() was called");
        $("#Oval").attr("hidden", false);
        $("#SiriWave").attr("hidden", true);
    }


    // Other things like siriWave setup
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 800,
        height: 200,
        style: "ios9",
        amplitude: "1",
        speed: "0.30",
        autostart: true
    });

    $("#MicBtn").click(function() {
        eel.playSound1();
        $("#Oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.allCommands(); // start listening
    });

    function doc_keyUp(e) {
        // this would test for whichever key is 40 (down arrow) and the ctrl key at the same time

        if (e.key === 'j' && e.metaKey) {
            eel.playAssistantSound()
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands();
        }
    }
    document.addEventListener('keyup', doc_keyUp, false);


    function PlayAssistant(message) {
        if (message != "") {
            console.log("Sending to Python:", message); // ✅ Debug log

            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands(message); // pass message
            $("#chatbox").val("");
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);
        }
    }


    // toogle fucntion to hide and display mic and send button 
    function ShowHideButton(message) {
        if (message.length == 0) {
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);
        } else {
            $("#MicBtn").attr('hidden', true);
            $("#SendBtn").attr('hidden', false);
        }
    }


    // key up event handler on text box
    $("#chatbox").keyup(function() {

        let message = $("#chatbox").val();
        ShowHideButton(message)

    });

    // send button event handler
    $("#SendBtn").click(function() {

        let message = $("#chatbox").val()
        PlayAssistant(message)

    });


    // enter press event handler on chat box
    $("#chatbox").keypress(function(e) {
        key = e.which;
        if (key == 13) {
            let message = $("#chatbox").val()
            PlayAssistant(message)
        }
    });


    eel.expose(senderText);

    function senderText(message) {
        console.log("senderText:", message);
        let chatBox = document.getElementById("chat-canvas-body");
        if (message.trim() !== "") {
            chatBox.innerHTML += `
        <div class="row justify-content-end mb-4">
            <div class="width-size">
                <div class="sender_message">${message}</div>
            </div>
        </div>`;
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    }

    eel.expose(receiverText);

    function receiverText(message) {
        console.log("receiverText:", message);
        let chatBox = document.getElementById("chat-canvas-body");
        if (message.trim() !== "") {
            chatBox.innerHTML += `
        <div class="row justify-content-start mb-4">
            <div class="width-size">
                <div class="receiver_message">${message}</div>
            </div>
        </div>`;
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    }





});