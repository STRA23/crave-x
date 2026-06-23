function searchFood(){

    let input =
    document.getElementById("search")
    .value
    .toLowerCase();

    let foods =
    document.querySelectorAll(".food-card");

    foods.forEach(food => {

        if(
            food.innerText
            .toLowerCase()
            .includes(input)
        ){
            food.style.display="block";
        }
        else{
            food.style.display="none";
        }

    });
}