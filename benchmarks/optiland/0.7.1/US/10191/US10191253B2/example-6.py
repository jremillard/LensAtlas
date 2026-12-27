"""US10191253B2/example-6: camera lens, 13 elements, 24.59 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24.59 / 1.29
HALF_FIELD = 25.815

ROWS = [  # radius, thickness, (index, Abbe number)
    (1822.498, 1.5, (1.48749, 70.23)),  # 1
    (24.046, 4.33, None),
    (104.293, 1.2, (1.497, 81.61)),
    (85.426, 0.4, None),
    (33.165, 6.73, (2.00069, 25.46)),  # 5
    (-41.379, 1.2, (1.58144, 40.75)),
    (21.826, 6.38, None),
    (-26.782, 1.2, (1.85478, 24.8)),
    (25.731, 7.42, (1.6968, 55.53)),
    (-36.641, 0.2, None),  # 10
    (52.705, 5.13, (1.72916, 54.68)),
    (-51.343, 0.2, None),
    (46.341, 3.42, (1.43875, 94.93)),
    (-290.158, 0.6, None),
    (INF, 3.4, None),  # 15: stop
    (70.509, 1.2, (1.7432, 49.34)),
    (24.442, 12.53, None),
    (466.56, 3.82, (1.72916, 54.68)),
    (-36.184, 0.2, None),
    (22.789, 5.31, (2.001, 29.13)),  # 20
    (-224.725, 1.2, (1.85478, 24.8)),
    (16.31, 2.53, None),
    (40.941, 1.79, (1.72916, 54.68)),
    (84.296, 11.94, None),
    (INF, 2.66, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.20042e-05, 2.38213e-09, -2.73467e-12),
    4: (0.0, -5.23359e-07, 7.45881e-09, 1.61344e-11),
    16: (0.0, -1.14003e-05, 1.53037e-08, 0.0),
    17: (0.0, -7.07063e-06, 7.53398e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-6")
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
