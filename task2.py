import numpy as np
import matplotlib.pyplot as plt


def f(x: np.ndarray | float) -> np.ndarray | float:
	return x ** 2


def monte_carlo_integral(
	func,
	a: float,
	b: float,
	n_points: int = 100_000,
	seed: int = 42,
) -> tuple[float, float, np.ndarray, np.ndarray, np.ndarray]:
	if n_points <= 0:
		raise ValueError("Кількість точок має бути більшою за нуль")
	if a >= b:
		raise ValueError("Нижня межа має бути меншою за верхню")

	rng = np.random.default_rng(seed)

	x_samples = rng.uniform(a, b, n_points)
	y_samples = rng.uniform(0, func(b), n_points)

	under_curve = y_samples <= func(x_samples)
	rectangle_area = (b - a) * func(b)
	estimate = rectangle_area * np.mean(under_curve)

	return estimate, rectangle_area, x_samples, y_samples, under_curve


def plot_integration(a: float, b: float, show_plot: bool = False) -> None:
	x = np.linspace(-0.5, 2.5, 400)
	y = f(x)

	fig, ax = plt.subplots()
	ax.plot(x, y, "r", linewidth=2)

	ix = np.linspace(a, b)
	iy = f(ix)
	ax.fill_between(ix, iy, color="gray", alpha=0.3)

	ax.set_xlim((float(x[0]), float(x[-1])))
	ax.set_ylim((0.0, float(np.max(y)) + 0.1))
	ax.set_xlabel("x")
	ax.set_ylabel("f(x)")
	ax.axvline(x=a, color="gray", linestyle="--")
	ax.axvline(x=b, color="gray", linestyle="--")
	ax.set_title(f"Графік інтегрування f(x) = x^2 від {a} до {b}")
	plt.grid()
	plt.show()
	


def main() -> None:
	a = 0
	b = 2
	n_points = 100_000

	plot_integration(a, b, show_plot=False)

	mc_result, _, _, _, _ = monte_carlo_integral(f, a, b, n_points=n_points, seed=42)
	analytic_result = (b ** 3 - a ** 3) / 3

	print("Метод Монте-Карло")
	print(f"Кількість випадкових точок: {n_points}")
	print(f"Оцінка інтеграла: {mc_result:.8f}")
	print("Аналітичний результат")
	print(f"Значення інтеграла: {analytic_result:.8f}")
	print(f"Абсолютна похибка Монте-Карло: {abs(mc_result - analytic_result):.8f}")

	try:
		import scipy.integrate as spi

		quad_result, quad_error = spi.quad(f, a, b)
		print("Перевірка через scipy.integrate.quad")
		print(f"quad результат: {quad_result:.8f}")
		print(f"Оцінка похибки quad: {quad_error:.2e}")
		print(f"Різниця між Монте-Карло і quad: {abs(mc_result - quad_result):.8f}")
	except ImportError:
		print("SciPy не встановлено, перевірку через quad пропущено.")


if __name__ == "__main__":
	main()
