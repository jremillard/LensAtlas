"""Zoom lens, 6 elements, 28.84 to 77.6 mm, f/4.8 to 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d9, d13
    1: (3.32, 10.3, 6.70047),
    2: (4.0, 4.29, 28.445226),
    3: (3.04, 2.0, 50.753218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.6768e-05, -2.5018e-07, 3.6832e-09, -5.1894e-11),
    8: (0.0, 0.00017782, -2.6727e-07, -8.0708e-09, 0.0),
    10: (0.0, 0.00017744, -4.6702e-06, 1.0962e-07, -4.7833e-10),
    11: (0.0, 5.1801e-05, -1.3158e-06, -1.1327e-08, 5.1146e-10),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-38.0, 2.0, 1.52542),  # 1
        (-38.411, d2, None),
        (-11.589, 1.0, 1.8061),
        (-59.753, 0.2, None),
        (14.307, 4.18, 1.48749),  # 5
        (-27.681, 0.51, None),
        (55.773, 2.17, 1.58313),
        (-17.4, 1.0, None),
        (INF, d9, None),
        (-62.811, 2.53, 1.58423),  # 10
        (-36.37, 4.53, None),
        (-9.0, 1.4, 1.741),
        (-38.62, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6781769B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
