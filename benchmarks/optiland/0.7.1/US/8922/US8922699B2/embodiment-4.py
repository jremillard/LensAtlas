"""US8922699B2/embodiment-4: zoom lens, 16 elements, 18.55 to 101.75 mm, f/3.58 to 4.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d22, d25
    1: (18.55, 3.58, 1.2, 32.338, 1.005, 15.773),
    2: (43.48, 3.9, 18.322, 15.215, 5.226, 11.552),
    3: (101.75, 4.1, 30.738, 2.8, 8.768, 8.009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.26807e-05, 1.46574e-09, -1.1182e-10, -2.44079e-13),
    16: (0.0, 3.18362e-05, -3.28129e-08, 0.0, 0.0),
    17: (0.0, -5.54291e-06, -4.94157e-08, 1.24417e-10, 1.53306e-12),
    25: (0.0, 8.49625e-07, -3.3344e-07, 5.4319e-09, -4.75194e-11),
}  # fmt: skip


def rows(d5, d13, d22, d25):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (93.092, 1.5, (1.84666, 23.8)),  # 1
        (52.6581, 9.935, (1.59282, 68.6)),
        (-1003.1742, 0.3, None),
        (46.4567, 5.793, (1.72916, 54.7)),
        (142.2925, d5, None),  # 5
        (162.6299, 1.1, (2.001, 29.1)),
        (15.2134, 5.717, None),
        (-38.8318, 0.8, (1.881, 40.1)),
        (63.4078, 0.5, None),
        (31.7217, 4.033, (1.92286, 20.9)),  # 10
        (-36.254, 0.5, None),
        (-27.3546, 0.8, (1.7725, 49.6)),
        (200.5999, d13, None),
        (INF, 1.2, None),  # 14: stop
        (18.9809, 3.373, (1.58313, 59.5)),  # 15
        (-113.199, 2.0, None),
        (47.1293, 3.251, (1.59201, 67)),
        (-30.0321, 0.8, (1.72825, 28.3)),
        (-66.9897, 0.5, None),
        (34.1161, 0.8, (1.91082, 35.3)),  # 20
        (12.3129, 4.262, (1.48749, 70.5)),
        (-30.0706, d22, None),
        (154.0318, 2.688, (1.84666, 23.8)),
        (-20.1766, 0.8, (1.85135, 40.1)),
        (16.6588, d25, None),  # 25
        (198.0106, 4.858, (1.497, 81.6)),
        (-20.1735, 0.8, None),
        (-16.8842, 1.1, (1.92286, 20.9)),
        (-24.6555, 13.276, None),
        (INF, 2.0, (1.5168, 64.2)),  # 30
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922699B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
