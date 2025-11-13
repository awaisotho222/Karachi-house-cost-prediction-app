document.getElementById('priceForm').addEventListener('submit', function(e){
    e.preventDefault();

    let formData = new FormData(this);
    
    fetch('/predict', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if(data.price){
            document.getElementById('result').innerText = `💰 Estimated Price: PKR ${data.price.toLocaleString()}`;
        } else {
            document.getElementById('result').innerText = `❌ Error: ${data.error}`;
        }
    })
    .catch(err => {
        document.getElementById('result').innerText = `❌ Error: ${err}`;
    });
});
