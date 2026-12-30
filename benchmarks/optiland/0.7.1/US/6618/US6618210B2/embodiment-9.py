"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.74 to 3.83. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d16
    1: (18.29793, 3.72779, 6.49849),
    2: (7.99696, 2.79199, 10.56281),
    3: (1.4, 3.65481, 18.38607),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00086004, -1.3646e-05, 1.6576e-06),
    8: (0.0, -2.893e-05, 6.0475e-06, -1.4072e-07),
    14: (0.0, 0.0016825, 1.08e-05, 3.9927e-06),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.088, 2.3, 1.84666),  # 1
        (-35.1849, 0.2, None),
        (-65.7634, 1.0, 1.72916),
        (4.461, 3.1218, None),
        (13.0318, 1.1, 1.49241),  # 5
        (19.9534, d6, None),
        (INF, 1.0, None),
        (14.3782, 1.0, 1.49241),
        (19.8421, 0.1, None),
        (5.44, 2.5, 1.51633),  # 10
        (-52.8689, 1.0, 1.7847),
        (14.9521, 0.8, None),
        (-987.0956, 1.2, 1.49241),
        (982.9308, d14, None),
        (15.7957, 1.8, 1.48749),  # 15
        (-17.0241, d16, None),
        (INF, 1.9, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.15, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618210B2/embodiment-9")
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
