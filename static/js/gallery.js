function openGallery(slug) {
    axios.get(`/category/${slug}/images/`)
        .then(response => {
            const images = response.data.images;
            const title = response.data.category;

            document.getElementById('modalTitle').innerText = title;
            const container = document.getElementById('modalImages');
            container.innerHTML = '';

            images.forEach(img => {
                const imageElement = document.createElement('img');
                imageElement.src = img.url;
                imageElement.alt = img.title;
                imageElement.onclick = () => openImageViewer(img.url, img.title);
                container.appendChild(imageElement);
            });

            document.getElementById('galleryModal').classList.remove('hidden');
        });
}

function closeGallery() {
    document.getElementById('galleryModal').classList.add('hidden');
}

function openImageViewer(src, title) {
    document.getElementById('largeImage').src = src;
    document.getElementById('imageTitle').innerText = title;
    document.getElementById('imageViewer').classList.remove('hidden');
}

function closeImageViewer() {
    document.getElementById('imageViewer').classList.add('hidden');
}
