document.addEventListener("DOMContentLoaded", function () {



// edit contact popup
    const modal = document.getElementById("editContactModal");
    const editForm = document.getElementById("editContactForm");

    const editButtons = document.querySelectorAll(".edit-contact-btn");

    const closeButton = document.getElementById("closeEditModal");
    const cancelButton = document.getElementById("cancelEditModal");

    // Open popup and fill contact details
    editButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const contactId = this.dataset.id;

            document.getElementById("editName").value = this.dataset.name;
            document.getElementById("editEmail").value = this.dataset.email;
            document.getElementById("editMessage").value = this.dataset.message;

            editForm.action = this.dataset.updateUrl;

            modal.classList.add("active");

        });

    });

    // Close popup
    function closeModal() {
        modal.classList.remove("active");
    }

    closeButton.addEventListener("click", closeModal);
    cancelButton.addEventListener("click", closeModal);









// end
});
