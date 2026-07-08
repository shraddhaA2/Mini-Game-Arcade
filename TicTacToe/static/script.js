const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const restartBtn = document.getElementById("restart");

const playerScore = document.getElementById("player-score");
const computerScore = document.getElementById("computer-score");

let player = 0;
let computer = 0;

cells.forEach(cell => {

    cell.addEventListener("click", function(){

        const index = this.dataset.index;

        fetch("/move",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                index:Number(index)
            })

        })

        .then(response=>response.json())

        .then(data=>{

            data.board.forEach((value,i)=>{

                cells[i].textContent = value;

            });

            statusText.textContent = data.status;

            if(data.status==="You Win!"){
                player++;
                playerScore.textContent=player;
            }

            if(data.status==="Computer Wins!"){
                computer++;
                computerScore.textContent=computer;
            }

        });

    });

});

restartBtn.addEventListener("click",()=>{

    fetch("/restart",{

        method:"POST"

    })

    .then(response=>response.json())

    .then(data=>{

        cells.forEach(cell=>{

            cell.textContent="";
            cell.classList.remove("win");

        });

        statusText.textContent="Your Turn";

    });

});