# Adaptive Optics Gym

A Gymnasium environment for simulating and controlling adaptive optics systems in telescopes.

## Project Structure

```
adaptive_optics_gym/
├── src/
│   ├── telescope_ao_env.py    # Main telescope adaptive optics environment
│   ├── animation.py           # Visualization and animation code
│   └── __init__.py
├── setup.py                   # Package installation
└── requirements.txt           # Dependencies

# Output directory (not in version control)
outputs/
└── exps/                      # Generated experiment outputs
    └── reconstruction/
        └── strehl_ratio/      # Animation outputs
```