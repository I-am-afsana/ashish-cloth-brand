
document.addEventListener('DOMContentLoaded', function () {

    // Confirm before removing an item
    document.querySelectorAll('.remove-link').forEach(function (link) {
        link.addEventListener('click', function (event) {
            if (!confirm('Are you sure you want to remove this item?')) {
                event.preventDefault();
            }
        });
    });

    // Prevent accidental empty checkout
    document.querySelectorAll('.checkout-form form').forEach(function (form) {
        form.addEventListener('submit', function (event) {
            const address = form.querySelector('textarea[name="address"]');

            if (!address.value.trim()) {
                event.preventDefault();
                alert('Please enter your delivery address.');
            }
        });
    });

});
