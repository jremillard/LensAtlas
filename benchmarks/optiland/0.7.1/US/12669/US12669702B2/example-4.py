"""US12669702B2/example-4: camera lens, 15 elements, 34 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 34 / 1.45
HALF_FIELD = 32.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (1008.881, 2.2, (1.58313, 59.4)),  # 1
    (37.867, 9.77, None),
    (-33.792, 2.26, (1.51633, 64.1)),
    (150.22, 0.92, None),
    (56.563, 11.24, (1.72916, 54.7)),  # 5
    (-25.521, 1.4, (1.85478, 24.8)),
    (-47.329, 5.0, None),
    (69.263, 4.62, (1.92286, 20.9)),
    (-143.958, 1.4, (1.77047, 29.7)),
    (-372.741, 1.0, None),  # 10
    (34.774, 6.44, (1.59522, 67.7)),
    (-159.435, 1.2, (1.77047, 29.7)),
    (39.476, 4.14, None),
    (INF, 9.61, None),  # 14: stop
    (-20.038, 1.2, (1.77047, 29.7)),  # 15
    (65.751, 3.53, (1.59522, 67.7)),
    (-138.789, 0.15, None),
    (69.921, 9.71, (1.59522, 67.7)),
    (-32.397, 0.15, None),
    (99.627, 7.27, (1.7645, 49.1)),  # 20
    (-39.978, 1.0, None),
    (312.128, 7.93, (2.001, 29.1)),
    (-44.888, 1.2, (1.738, 32.3)),
    (49.387, 7.45, None),
    (-38.427, 1.2, (1.6134, 44.3)),  # 25
    (-100.507, 11.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.40116e-06, 3.0375e-10, 2.83362e-11, 0.0),
    20: (0.0, -7.2552e-06, -5.03423e-09, -4.0655e-12, 1.24966e-14),
    21: (0.0, 4.93121e-06, -4.25761e-09, -7.38139e-12, 3.02796e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12669702B2/example-4")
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
