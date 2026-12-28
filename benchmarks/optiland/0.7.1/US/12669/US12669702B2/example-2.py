"""US12669702B2/example-2: camera lens, 15 elements, 34.09 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 34.09 / 1.45
HALF_FIELD = 32.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.572, 2.0, (1.58313, 59.4)),  # 1
    (34.245, 9.15, None),
    (-30.59, 1.2, (1.56732, 42.8)),
    (53.915, 2.3, None),
    (62.944, 11.42, (1.83481, 42.7)),  # 5
    (-23.941, 1.4, (1.85478, 24.8)),
    (-47.25, 3.03, None),
    (57.044, 4.07, (1.92286, 20.9)),
    (-2074.345, 0.99, None),
    (30.498, 3.7, (1.59522, 67.7)),  # 10
    (58.291, 1.2, (1.85478, 24.8)),
    (27.083, 5.61, None),
    (INF, 10.38, None),  # 13: stop
    (-27.657, 5.45, (1.43875, 94.7)),
    (-15.312, 1.0, (1.77047, 29.7)),  # 15
    (-76.877, 0.15, None),
    (78.338, 10.14, (1.497, 81.5)),
    (-26.67, 0.15, None),
    (-351.94, 4.9, (1.804, 46.5)),
    (-39.592, 1.0, None),  # 20
    (65.421, 7.46, (2.001, 29.1)),
    (-63.24, 1.2, (1.738, 32.3)),
    (35.661, 6.94, None),
    (-52.972, 1.0, (1.6134, 44.3)),
    (110.397, 0.2, None),  # 25
    (59.973, 4.12, (1.59522, 67.7)),
    (1144.661, 13.67, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.12964e-06, -1.52028e-09, 1.93728e-11, 0.0),
    19: (0.0, -8.83374e-06, -2.00315e-09, -1.99539e-12, -1.41539e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12669702B2/example-2")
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
