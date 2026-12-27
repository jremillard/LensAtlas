"""US10191253B2/example-4: camera lens, 13 elements, 17.27 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 17.27 / 1.29
HALF_FIELD = 36.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.946, 1.5, (1.48749, 70.23)),  # 1
    (14.406, 9.15, None),
    (130.753, 1.2, (1.58313, 59.38)),
    (27.135, 0.76, None),
    (28.653, 6.18, (2.00069, 25.46)),  # 5
    (-33.821, 1.2, (1.58144, 40.75)),
    (20.407, 5.07, None),
    (-25.734, 1.2, (1.80518, 25.42)),
    (25.0, 6.18, (1.6968, 55.53)),
    (-35.122, 0.2, None),  # 10
    (63.389, 5.66, (1.72916, 54.68)),
    (-31.891, 0.7, None),
    (INF, 0.4, None),  # 13: stop
    (35.85, 2.94, (1.497, 81.61)),
    (244.348, 2.62, None),  # 15
    (92.337, 1.2, (1.854, 40.39)),
    (25.577, 9.83, None),
    (54.229, 4.71, (1.59522, 67.74)),
    (-43.438, 0.2, None),
    (30.927, 5.69, (2.001, 29.13)),  # 20
    (-89.137, 1.2, (1.80518, 25.42)),
    (18.359, 1.76, None),
    (36.962, 2.79, (1.72916, 54.68)),
    (1389.522, 11.49, None),
    (INF, 2.66, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.99067e-05, 6.32029e-09, -1.75482e-10),
    4: (0.0, -5.579e-06, -7.59483e-09, -1.60555e-10),
    16: (0.0, -2.381e-06, 4.81486e-09, -7.43803e-14),
    17: (0.0, 3.21789e-06, 3.58266e-09, 7.48716e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-4")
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
