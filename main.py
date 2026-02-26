import numpy as np
from heat_solver import HeatEquationSolver
from visualize import plot_snapshots, create_animation

def main():
    print("Решение задачи Коши для уравнения теплопроводности")
    L = float(input("Введите полуширину области L (например, 10): "))
    N = int(input("Введите число узлов по пространству (например, 101): "))
    a = float(input("Введите коэффициент температуропроводности a (например, 0.1): "))
    tau = float(input("Введите шаг по времени tau (например, 0.01): "))
    T = float(input("Введите конечное время T (например, 5.0): "))
    
    def u0(x):
        return np.exp(-x**2) 
    
    solver = HeatEquationSolver(L, N, a, tau, T, u0)
    
    solver.solve(save_every=0.5)
    
    x, snapshots = solver.get_solution()
    
    plot_snapshots(x, snapshots)

    anim = create_animation(x, snapshots, interval=200)

if __name__ == "__main__":
    main()