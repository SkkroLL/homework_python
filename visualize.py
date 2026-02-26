import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

def plot_snapshots(x, snapshots):
    
    """
    Строит несколько графиков в разные моменты времени.
    snapshots: список кортежей (t, u)
    """
    
    plt.figure(figsize=(10, 6))
    for t, u in snapshots:
        plt.plot(x, u, label=f't = {t:.2f}')
    plt.xlabel('x')
    plt.ylabel('u(x,t)')
    plt.title('Решение уравнения теплопроводности')
    plt.legend()
    plt.grid(True)
    plt.show()

def create_animation(x, snapshots, interval=100):
    
    """
    Создаёт анимацию.
    snapshots: список кортежей (t, u)
    interval: задержка между кадрами в миллисекундах.
    """
    
    fig, ax = plt.subplots()
    ax.set_xlim(x.min(), x.max())
    all_u = np.concatenate([u for _, u in snapshots])
    ax.set_ylim(all_u.min(), all_u.max())
    ax.set_xlabel('x')
    ax.set_ylabel('u')
    ax.set_title('Эволюция температуры')
    ax.grid(True)
    
    line, = ax.plot([], [], lw=2)
    time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes)
    
    def init():
        line.set_data([], [])
        time_text.set_text('')
        return line, time_text
    
    def animate(i):
        t, u = snapshots[i]
        line.set_data(x, u)
        time_text.set_text(f't = {t:.2f}')
        return line, time_text
    
    anim = FuncAnimation(fig, animate, init_func=init,
                         frames=len(snapshots), interval=interval, blit=True)
    plt.show()
    return anim  