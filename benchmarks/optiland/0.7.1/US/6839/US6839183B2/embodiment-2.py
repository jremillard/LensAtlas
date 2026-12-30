"""Wide zoom lens for a digital camera, 4.33-10.3 mm, f/2.40, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (12.96, 1.45, 2.944, 1.00137),
    2: (6.02, 4.54, 2.775, 1.001667),
    3: (1.36, 9.14, 2.663, 1.005239),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    4: (0.0, -0.000985208, 0.0, -5.68757e-05, 0.0, 3.93763e-06, 0.0, -2.94448e-07, 0.0, -5.86638e-09, 0.0, 1.1344e-09, -3.404e-11, 0.0, 0.0, -3.48568e-14),
    8: (0.0, -0.000280888, 0.0, -1.4668e-05, 0.0, 9.27344e-07, 0.0, -4.72264e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000555782, 4.65359e-05, 0.0, 0.0, -4.36558e-06, 0.0, 3.66469e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000228823, 0.0, 2.70113e-05, 0.0, -2.14113e-06, 0.0, 7.50132e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (31.113, 2.11, 1.7725),  # 1
        (6.771, 1.28, None),
        (12.954, 1.01, 1.7433),
        (4.812, 1.29, None),
        (8.371, 2.28, 1.72825),  # 5
        (76.3543, d6, None),
        (INF, 1.0, None),
        (5.183, 2.71, 1.73077),
        (-26.026, 0.33, None),
        (-15.984, 0.8, 1.80518),  # 10
        (4.855, 0.4, None),
        (7.141, 2.69, 1.56384),
        (-10.77, d13, None),
        (13.431, 1.67, 1.48749),
        (163.76, d15, None),  # 15
        (INF, 3.25, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839183B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
