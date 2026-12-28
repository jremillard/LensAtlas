"""US10203482B2/example-7: miniature camera lens, 6 elements, 3.84 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.84 / 2.16
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.271, None),  # 1: stop
    (1.437, 0.591, (1.5443, 55.86)),
    (5.668, 0.026, None),
    (6.528, 0.223, (1.6391, 23.25)),
    (2.922, 0.265, None),  # 5
    (4.617, 0.353, (1.5348, 55.66)),
    (5.829, 0.278, None),
    (6.839, 0.32, (1.6391, 23.25)),
    (6.074, 0.268, None),
    (-43.898, 0.535, (1.5348, 55.66)),  # 10
    (-1.21, 0.059, None),
    (-17.664, 0.508, (1.5348, 55.66)),
    (1.041, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.565, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9773, 3.518e-02, 3.941e-02, -1.363e-01, 2.039e-01, -1.466e-01, 0.0, 0.0),
    3: (0.0, -3.66e-01, 8.299e-01, -9.798e-01, 3.843e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.85e-01, 1.059e+00, -1.209e+00, 5.213e-01, 1.708e-02, 0.0, 0.0),
    5: (-25.0, 2.674e-02, 2.69e-01, -1.997e-01, 2.175e-02, 1.112e-01, 0.0, 0.0),
    6: (0.0, -1.661e-01, 1.42e-01, -2.435e-01, 2.078e-01, 0.0, 0.0, 0.0),
    7: (0.0, -1.178e-01, -6.37e-02, 1.589e-01, -2.506e-01, 1.634e-01, 0.0, 0.0),
    8: (0.00000653, -7.49e-02, -2.533e-01, 6.735e-01, -9.884e-01, 6.864e-01, -1.864e-01, 0.0),
    9: (0.0, -8.154e-02, -1.514e-01, 3.608e-01, -4.596e-01, 3.307e-01, -1.209e-01, 1.717e-02),
    10: (0.0, 8.974e-02, -1.013e-01, 4.82e-03, 4.231e-03, 0.0, 0.0, 0.0),
    11: (-8.613, 6.549e-02, 8.292e-02, -1.933e-01, 1.345e-01, -4.861e-02, 9.361e-03, -7.565e-04),
    12: (0.0, -8.688e-02, -2.917e-02, 4.679e-02, -1.659e-02, 2.523e-03, -1.415e-04, -7.668e-07),
    13: (-8.102, -8.975e-02, 2.903e-02, -6.732e-03, 9.187e-04, -6.836e-05, 2.511e-06, -3.133e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-7")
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
