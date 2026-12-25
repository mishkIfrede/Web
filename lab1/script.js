document.addEventListener('DOMContentLoaded', () => { // выполнем основной код после того, когда документ полностью загрузится
    // достаём все необходимые элементы через id
    const num1Input = document.getElementById('num1');
    const num2Input = document.getElementById('num2');
    const operationSelect = document.getElementById('operation');
    const calcBtn = document.getElementById('calcBtn');
    const resultEl = document.getElementById('result');

    calcBtn.addEventListener('click', () => { // подписываем кнопку на событие нажатия
        // сбрасываем предыдущее состояние результата
        resultEl.classList.remove('error', 'success');

        // получаем значения
        const num1 = parseFloat(num1Input.value);
        const num2 = parseFloat(num2Input.value);
        const operation = operationSelect.value;

        // проверка на корректность ввода
        if (isNaN(num1) || isNaN(num2)) {
            resultEl.textContent = 'Ошибка: введите оба числа!';
            resultEl.classList.add('error');
            return;
        }

        let result;
        // производим вычисление, записываем в результат
        switch (operation) {
            case '+':
                result = num1 + num2;
                break;
            case '-':
                result = num1 - num2;
                break;
            case '*':
                result = num1 * num2;
                break;
            case '/':
                if (num2 === 0) {
                    resultEl.textContent = 'Ошибка: деление на ноль невозможно!';
                    resultEl.classList.add('error');
                    return;
                }
                result = num1 / num2;
                break;
            default:
                resultEl.textContent = 'Неизвестная операция';
                resultEl.classList.add('error');
                return;
        }

        // округляем результат до 10 знаков
        result = Math.round(result * 1e10) / 1e10;

        resultEl.textContent = `Результат: ${result}`;
        resultEl.classList.add('success'); // операция завершилась успехом
    });
});s