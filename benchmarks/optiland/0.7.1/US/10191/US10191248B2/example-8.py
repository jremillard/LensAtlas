"""US10191248B2/example-8: miniature camera lens, 7 elements, 7.05 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.05 / 2.01
HALF_FIELD = 35.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.589, None),  # 1: stop
    (2.968, 1.0, (1.5438, 55.57)),
    (100.0, 0.049, None),
    (3.187, 0.28, (1.6391, 23.25)),
    (2.113, 0.807, None),  # 5
    (-100.0, 0.375, (1.5438, 55.57)),
    (119.1, 0.228, None),
    (7.612, 0.888, (1.5438, 55.57)),
    (-104.117, 0.296, None),
    (-2.842, 0.612, (1.6391, 23.25)),  # 10
    (-3.793, 0.206, None),
    (4.611, 1.078, (1.5438, 55.57)),
    (12.267, 0.878, None),
    (-67.257, 0.95, (1.5438, 55.57)),
    (4.145, 0.22, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.655, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.496e-03, -3.122e-04, 1.43e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 4.159e-03, 8.039e-04, -2.641e-04, 1.007e-05, 0.0, 0.0, 0.0),
    4: (0.0, -4.087e-02, 1.221e-02, -2.252e-03, 1.153e-04, 0.0, 0.0, 0.0),
    5: (0.0, -5.062e-02, 1.313e-02, -2.53e-03, 1.515e-04, 0.0, 0.0, 0.0),
    6: (0.0, 2.376e-05, -1.758e-03, 5.585e-04, -2.178e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.152e-02, 3.042e-04, 4.443e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.924e-02, -6.454e-04, 3.29e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.775e-02, 5.957e-04, -1.14e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.38e-02, 3.493e-03, -8.567e-04, 7.675e-05, 0.0, 0.0, 0.0),
    11: (-0.7226, 1.555e-03, 2.55e-03, -5.015e-04, 4.026e-05, 0.0, 0.0, 0.0),
    12: (0.0, -1.257e-02, 8.64e-04, -1.058e-03, 2.893e-04, -4.093e-05, 2.179e-06, 0.0),
    13: (0.0, 8.601e-03, -4.926e-03, 9.028e-04, -1.127e-04, 8.856e-06, -3.819e-07, 6.893e-09),
    14: (0.0, -2.701e-02, 1.101e-03, 3.866e-04, -5.222e-05, 2.677e-06, -5.824e-08, 3.689e-10),
    15: (-4.489, -2.291e-02, 2.499e-03, -2.222e-04, 1.387e-05, -4.794e-07, 6.643e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191248B2/example-8")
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
