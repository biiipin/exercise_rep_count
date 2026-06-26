const EXERCISE_LABELS = {

  pushup: "💪 Push-Up",

  squat: "🏋️ Squat",

  jumpingjack: "🤸 Jumping Jack",

  skipping: "🪢 Skipping"

};


let activeExercise = null;



// ================= MODAL =================


function openModal(exercise) {

  activeExercise = exercise;


  document
  .getElementById("modal-exercise-label")
  .textContent = EXERCISE_LABELS[exercise] || exercise;


  document
  .getElementById("modal")
  .classList
  .add("show");


  setTimeout(() => {

    document
    .getElementById("playerName")
    .focus();

  },100);

}



function closeModal(){

  document
  .getElementById("modal")
  .classList
  .remove("show");


  document
  .getElementById("playerName")
  .value = "";


}



// ================= LAUNCH =================


async function launchGame(){


  const name =
  document
  .getElementById("playerName")
  .value
  .trim();



  if(!name){

    alert("Please enter your name.");

    return;

  }



  // SAVE BEFORE RESET

  const selectedExercise = activeExercise;



  closeModal();



  document
  .getElementById("loading-msg")
  .textContent =
  "Starting exercise... Camera window opening.";



  document
  .getElementById("loading")
  .classList
  .add("show");




  try{


    const res = await fetch("/api/launch",{


      method:"POST",


      headers:{

        "Content-Type":"application/json"

      },


      body:JSON.stringify({

        name:name,

        exercise:selectedExercise

      })


    });




    const data = await res.json();




    document
    .getElementById("loading")
    .classList
    .remove("show");





    if(res.ok){



      await refreshLeaderboard();



      showToast(

        `${name} scored ${data.score} reps!`

      );



    }
    else{


      alert(

        data.error || "Unknown error"

      );


    }



  }

  catch(error){



    document
    .getElementById("loading")
    .classList
    .remove("show");



    alert(

      "Server error: " + error.message

    );


  }


}




// ================= LEADERBOARD =================



async function refreshLeaderboard(){


  try{


    const res =
    await fetch("/api/leaderboard");



    const data =
    await res.json();




    const rankClass =
    ["","gold","silver","bronze"];





    for(const [exercise,entries] of Object.entries(data)){



      const list =
      document.querySelector(
        `#lb-${exercise} .lb-list`
      );



      if(!list) continue;



      list.innerHTML="";




      if(!entries || entries.length===0){


        list.innerHTML =
        '<li class="lb-empty">No scores yet</li>';


        continue;

      }




      entries.forEach((item,index)=>{


        const li =
        document.createElement("li");



        li.className =
        "lb-row " +
        (rankClass[index+1] || "");




        li.innerHTML = `


        <span class="lb-rank">
        ${index+1}
        </span>


        <span class="lb-name">
        ${item.name}
        </span>


        <span class="lb-score">
        ${item.score}
        </span>


        `;



        list.appendChild(li);



      });



    }



  }

  catch(e){

    console.log(e);

  }


}





// ================= TOAST =================


function showToast(message){


  const toast =
  document.createElement("div");



  toast.className="toast";


  toast.textContent=message;



  document.body.appendChild(toast);



  setTimeout(()=>{

    toast.classList.add("show");

  },10);



  setTimeout(()=>{

    toast.classList.remove("show");

  },3000);



  setTimeout(()=>{

    toast.remove();

  },3500);



}




// ================= KEYBOARD =================



document.addEventListener(
"keydown",
(e)=>{


  const modal =
  document
  .getElementById("modal")
  .classList
  .contains("show");



  if(e.key==="Escape" && modal){

    closeModal();

  }



  if(e.key==="Enter" && modal){

    launchGame();

  }



});




// ================= INITIAL LOAD =================


refreshLeaderboard();