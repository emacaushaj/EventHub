
// EventHub - Events listing functionality

document.addEventListener("DOMContentLoaded", () => {

    // Select page elements
    const searchInput = document.getElementById("event-search");
    const filterButtons = document.querySelectorAll(".filter-button");
    const eventCards = document.querySelectorAll(".directory-card");
    const eventCount = document.getElementById("event-count");
    const eventsGrid = document.getElementById("events-grid");
    const emptyState = document.getElementById("events-empty");
    const resetButton = document.getElementById("reset-filters");

    // Ensure the required elements exist
    if (
        !searchInput ||
        !eventCount ||
        !eventsGrid ||
        !emptyState ||
        !resetButton
    ) {
        return;
    }

    // Default selected category
    let activeCategory = "all";

    // Update the selected category button
    function updateActiveFilter() {

        filterButtons.forEach((button) => {

            const isActive =
                button.dataset.category === activeCategory;

            button.classList.toggle("active", isActive);

            button.setAttribute(
                "aria-pressed",
                String(isActive)
            );

        });

    }

    // Filter events by search term and category
    function filterEvents() {

        const searchTerm = searchInput.value
            .trim()
            .toLowerCase();

        let visibleCount = 0;

        eventCards.forEach((card) => {

            const category = card.dataset.category;

            const title = card
                .querySelector("h3")
                .textContent
                .toLowerCase();

            const description = card
                .querySelector(".directory-description")
                .textContent
                .toLowerCase();

            const location = card
                .querySelector(".directory-location")
                .textContent
                .toLowerCase();

            const matchesSearch =
                title.includes(searchTerm) ||
                description.includes(searchTerm) ||
                location.includes(searchTerm);

            const matchesCategory =
                activeCategory === "all" ||
                category === activeCategory;

            const isVisible =
                matchesSearch && matchesCategory;

            card.hidden = !isVisible;

            if (isVisible) {
                visibleCount++;
            }

        });

        // Update the number of matching events
        eventCount.textContent =
            visibleCount === 1
                ? "1 event found"
                : `${visibleCount} events found`;

        // Show the empty state when no events match
        eventsGrid.hidden = visibleCount === 0;
        emptyState.hidden = visibleCount !== 0;

    }

    // Search while the user types
    searchInput.addEventListener("input", filterEvents);

    // Handle category selection
    filterButtons.forEach((button) => {

        button.addEventListener("click", () => {

            activeCategory = button.dataset.category;

            updateActiveFilter();
            filterEvents();

        });

    });

    // Clear search and category filters
    resetButton.addEventListener("click", () => {

        searchInput.value = "";
        activeCategory = "all";

        updateActiveFilter();
        filterEvents();

        searchInput.focus();

    });

    // Initialize the page
    updateActiveFilter();
    filterEvents();

});
