# robot-yesaya

Nama            : Yesaya Situmorang
NIM             : 4222401045
Mata Kuliah     : Arsitektur Sistem Robot Cerdas

Tugas Monorepo tugas praktikum sistem robot cerdas (Git workflow, PID controller, dan CI).

## Struktur Repositori
- `docker/` — konfigurasi container
- `docs/` — dokumentasi proyek
- `firmware/` — kode mikrokontroler
- `hardware/` — desain mekanik & elektrikal
- `ros2_ws/src/robot_control/` — implementasi `PIDController` dan unit test

## Menjalankan Simulasi PID
```bash
python3 ros2_ws/src/robot_control/pid.py