
// 1. Get all our rating buttons
const ratingButtons = document.querySelectorAll(".rating-option");

// 2. Get the other elements we need
const selectedRating = document.getElementById("selected-rating");
const ratingFeedback = document.getElementById("rating-feedback");
const cookieSection = document.getElementById("cookie-section");
const cookieSelect = document.getElementById("cookies");

// 3. Feedback for each rating
const feedback = {
    1: "Terrible experience 😨",
    2: "Very disappointing 😰",
    3: "Not a great ride 🥴",
    4: "Could have been better 😠",
    5: "An average experience 😬",
    6: "It was okay 🫤",
    7: "A good ride 🙂",
    8: "A very good ride ☺️",
    9: "Excellent experience 😁",
    10: "Absolutely wonderful! 🥰"
};


// 4. What happens when someone selects a rating?
ratingButtons.forEach(button => {

    button.addEventListener("click", () => {

        // Get the selected number
        const rating = Number(button.dataset.rating);

        // Store the number in our hidden input
        selectedRating.value = rating;

        // Remove previous selection
        ratingButtons.forEach(item => {
            item.classList.remove("selected");
        });

        // Highlight the newly selected button
        button.classList.add("selected");

        // Update feedback
        ratingFeedback.textContent = feedback[rating];

        // Show cookie bonus for ratings of 8+
        if (rating >= 8) {

            cookieSection.hidden = false;

        } else {

            cookieSection.hidden = true;

            // Reset cookie selection
            cookieSelect.value = "0";
        }

    });

});
