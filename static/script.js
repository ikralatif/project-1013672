let card = document.getElementById("card");

if (card) {
    let front = document.getElementById("front")
    let back = document.getElementById("back")
    let answers = document.getElementById("answers")

    card.addEventListener("click",function (){
        front.hidden = !front.hidden;
        back.hidden = !back.hidden;
        answers.hidden = false;
    });
}