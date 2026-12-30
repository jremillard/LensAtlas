"""Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (0.25, 1.66, 0.79, 0.6462505),
    2: (1.33, 0.58, 0.3, 1.135654),
    3: (1.79, 0.12, 0.79, 0.6511324),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (10.7657, 0.136, 1.80518),  # 1
        (2.8816, 0.5589, 1.60311),
        (-9.0104, 0.0302, None),
        (2.185, 0.3323, 1.804),
        (5.7055, d5, None),  # 5
        (34.3816, 0.0755, 1.883),
        (0.7569, 0.3323, None),
        (-1.1128, 0.0755, 1.51742),
        (1.1128, 0.2417, 1.80518),
        (-10.4031, d10, None),  # 10
        (INF, 0.16, None),
        (1.9442, 0.3474, 1.60311),
        (-4.3883, d13, None),
        (7.4116, 0.0906, 1.84666),
        (1.6786, 0.0302, None),  # 15
        (2.0404, 0.3625, 1.51633),
        (-1.8139, 0.0302, None),
        (3.8459, 0.2719, 1.48749),
        (-151.0575, 0.7553, None),
        (INF, 0.8459, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
