import numpy as np

class HeatEquationSolver:
    """
    Решатель одномерного уравнения теплопроводности явной схемой.
    """
    def __init__(self, L, N, a, tau, T, u0_func):
        self.L = L
        self.N = N
        self.a = a
        self.tau = tau
        self.T = T
        self.u0_func = u0_func
        
        self.x = np.linspace(-L, L, N)
        self.h = self.x[1] - self.x[0] 
        

        self.sigma = a * tau / self.h**2
        if self.sigma > 0.5:
            print(f"Предупреждение: sigma = {self.sigma:.3f} > 0.5, схема может быть неустойчивой!")
        else:
            print(f"sigma = {self.sigma:.3f} (устойчиво)")
        

        self.u = u0_func(self.x).copy()  

        self.u_new = np.zeros_like(self.u)
        
        self.snapshots = [(0.0, self.u.copy())]
        
    def solve(self, save_every=None):
        """
        Выполнить расчёт до времени T.
        save_every: если задано, сохранять решение каждые save_every секунд.
        """
        t = 0.0
        step = 0
        next_save = save_every if save_every else None
        
        while t < self.T - 1e-8:
            self._step()
            t += self.tau
            step += 1
            
            if save_every and t >= next_save:
                self.snapshots.append((t, self.u.copy()))
                next_save += save_every
        
        if save_every and (self.snapshots[-1][0] < self.T - 1e-8):
            self.snapshots.append((self.T, self.u.copy()))
    
    def _step(self):
        """
        Один шаг явной схемы.
        Внутренний метод, не вызывается напрямую.
        """
        self.u_new[1:-1] = (self.sigma * self.u[:-2] +
                             (1 - 2 * self.sigma) * self.u[1:-1] +
                             self.sigma * self.u[2:])
        self.u_new[0] = 0.0
        self.u_new[-1] = 0.0
        self.u, self.u_new = self.u_new, self.u
    
    def get_solution(self):
        """Возвращает массив x и список моментов времени и решений."""
        return self.x, self.snapshots