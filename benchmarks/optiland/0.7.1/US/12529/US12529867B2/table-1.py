"""US12529867B2/table-1: miniature camera lens, 6 elements, 4.057 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.057 / 2.2
HALF_FIELD = 44.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.243, None),  # 1: stop
    (1.817, 0.533, (1.5439, 55.951)),
    (4.875, 0.057, None),
    (3.131, 0.226, (1.6355, 23.972)),
    (2.338, 0.277, None),  # 5
    (5.096, 0.377, (1.535, 55.711)),
    (-10.005, 0.285, None),
    (-1.925, 0.901, (1.535, 55.711)),
    (-1.397, 0.028, None),
    (17.137, 0.965, (1.6613, 20.373)),  # 10
    (4.87, 0.467, None),
    (-3.903, 0.412, (1.535, 55.711)),
    (8.459, 0.35, None),
    (INF, 0.21, (1.5168, 64.212)),
    (INF, 0.295, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.25, 1.01e-02, -6.23e-03, 1.51e-02, -1.78e-02, -1.05e-03, 1.92e-02, -1.94e-02),
    3: (-190.0, -4.33e-02, 7.97e-02, -1.63e-02, -5.99e-02, -2.77e-02, 1.25e-02, 1.03e-02),
    4: (-65.1, -8.39e-02, 1.77e-01, -7.21e-02, -4.02e-02, -3.37e-02, -7.16e-03, 3.41e-02),
    5: (-23.8, 5.72e-02, 7.33e-03, 2.42e-02, 1.91e-03, -3.17e-02, -2.63e-02, 3.3e-02),
    6: (20.4, -8.21e-02, -3.41e-03, -6.97e-02, 1.58e-02, 3.38e-03, -1.08e-02, 8.73e-03),
    7: (-122.0, -1.51e-02, -1.14e-02, -2.02e-02, -2.48e-04, 6.04e-03, -5.54e-03, 6.17e-03),
    8: (-4.36, 4.75e-04, 3.35e-02, 1.56e-03, -2.62e-03, -8.2e-05, 4.13e-04, -1.93e-04),
    9: (-3.61, -6.35e-02, 2.71e-02, 1.28e-03, 3.01e-04, -3.65e-05, -1.25e-05, -2.11e-05),
    10: (99.5, -4.89e-02, -8.18e-03, 1.8e-03, -2.12e-04, -2.25e-04, -2.86e-05, 1.06e-05),
    11: (-43.8, -1.8e-02, -3.56e-04, 1.21e-04, 5.41e-06, -1.06e-06, -8.17e-08, 1.01e-08),
    12: (-1.34, -2.44e-03, 5.79e-04, 4.6e-05, 1.92e-07, -3.1e-07, -2.43e-08, 2.56e-09),
    13: (-15.2, -2.56e-02, 3.14e-03, -3.37e-04, 1.95e-05, -3.35e-07, -4.89e-08, 4.57e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12529867B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
