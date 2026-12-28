"""US12474551B2/example-8: camera lens, 11 elements, 29.194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 29.194 / 2.9
HALF_FIELD = 25.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (-67.3911, 1.29, (1.51633, 64.06)),  # 1
    (10.07842, 2.505, None),
    (31.05857, 0.82, (1.58313, 59.37)),
    (12.52622, 3.959, (1.7495, 35.28)),
    (-75.60569, 2.15, None),  # 5
    (INF, 4.787, None),  # 6: stop
    (67.03506, 3.398, (1.497, 81.54)),
    (-19.39792, 2.547, None),
    (-11.20208, 1.403, (1.77047, 29.74)),
    (26.88087, 5.478, (1.497, 81.54)),  # 10
    (-16.12545, 0.832, None),
    (38.87657, 4.959, (1.67686, 54.8)),
    (-16.02165, 2.0, None),
    (-435.70255, 1.923, (1.98613, 16.48)),
    (-44.88585, 0.5, None),  # 15
    (-56.64859, 1.699, (1.51602, 56.81)),
    (-32.00739, 0.85, (1.90043, 37.37)),
    (19.2273, 12.667, None),
    (110.00175, 4.636, (1.58313, 59.38)),
    (-44.99952, 19.325, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.087, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 7.1622011e-05, 0.0, -3.3757918e-06, 0.0, 6.6052255e-08, 0.0, 6.6765253e-10, 0.0, -6.4842713e-11, 0.0, 1.2557083e-12, 0.0, -8.2810496e-15, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -3.782652e-05, 0.0, -3.0426797e-06, 0.0, -2.0645317e-08, 0.0, 5.1126824e-09, 0.0, -2.1792257e-10, 0.0, 4.0250135e-12, 0.0, -2.7904566e-14, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.6249935e-05, 0.0, -1.3169766e-07, 0.0, 2.5634962e-09, 0.0, -1.8504408e-11, 0.0, 1.6803302e-13, 0.0, -3.2209765e-15, 0.0, 2.6682905e-17, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 4.0751714e-05, 0.0, -2.1889408e-07, 0.0, 4.1191584e-09, 0.0, -2.7541253e-11, 0.0, 1.2961044e-13, 0.0, -2.3903722e-15, 0.0, 2.2957749e-17, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 1.541561e-05, -1.2498514e-06, -7.0169809e-09, 7.3651317e-10, 3.4002934e-10, 3.1662388e-11, 5.058136e-14, 4.9811466e-15, 4.0450391e-15, -5.442814e-16, 9.3095005e-18, 2.3760854e-18, -2.7850343e-19, -3.3106356e-20, 1.1067282e-21, 2.4552496e-24, 9.2158546e-24),
    20: (0.0, 1.1757716e-05, -6.1384342e-07, 2.9685985e-09, -2.4173763e-09, 1.0357058e-10, 1.4800031e-11, 1.9936957e-12, 1.4512695e-13, -3.8887908e-15, -5.5223835e-16, -1.3698012e-17, 3.1949555e-18, 1.0498428e-19, -2.8635695e-20, -2.5334929e-21, 1.8357606e-22, 5.1008987e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12474551B2/example-8")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
