// Массив путей к изображениям
const images = [
  'images/1.jpg',
  'images/2.jpg',
  'images/3.jpg',
  'images/4.jpg',
  'images/5.jpg'
];

// Получаем элементы DOM
const currentImage = document.getElementById('current-image');
const prevBtn = document.getElementById('prev-btn');
const nextBtn = document.getElementById('next-btn');
const counter = document.getElementById('counter');

// Текущий индекс изображения (начинаем с 0)
let currentIndex = 0;

// Функция обновления изображения и счётчика
function updateSlider() {
  currentImage.src = images[currentIndex];
  counter.textContent = `Изображение ${currentIndex + 1} из ${images.length}`;
}

// Обработчик кнопки «Вперёд»
nextBtn.addEventListener('click', () => {
  currentIndex = (currentIndex + 1) % images.length;
  updateSlider();
});

// Обработчик кнопки «Назад»
prevBtn.addEventListener('click', () => {
  currentIndex = (currentIndex - 1 + images.length) % images.length;
  updateSlider();
});

// Инициализация при загрузке страницы
updateSlider();
