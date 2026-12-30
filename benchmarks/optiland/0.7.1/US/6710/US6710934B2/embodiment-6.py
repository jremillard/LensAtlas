"""Zoom lens, 7 elements, 8.17 to 23.59 mm, f/2.82 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (19.458, 8.465, 2.915, 1.404359),
    2: (6.717, 16.752, 2.87, 1.399893),
    3: (2.45, 25.854, 2.004, 1.38989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.608787, -3.87634e-05, 4.17507e-07, -2.34979e-08, 8.86247e-11),
    6: (-4.399275, -0.000148111, -1.66945e-05, -6.30067e-07, 3.56648e-10),
    7: (1.661785, -7.80982e-05, -7.39383e-06, -5.74547e-07, 1.07518e-08),
    12: (29.76366, 5.61824e-05, -4.43075e-06, 1.63025e-07, -2.25716e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (200.0, 1.5, 1.7511),  # 1
        (6.685, 2.53, None),
        (12.19, 2.33, 1.8052),
        (36.19, d4, None),
        (INF, 0.62, None),  # 5
        (10.092, 3.4, 1.5145),
        (-13.017, 0.32, None),
        (16.592, 2.21, 1.835),
        (-7.811, 0.6, 1.6727),
        (5.555, d10, None),  # 10
        (21.143, 2.54, 1.5145),
        (-57.885, d12, None),
        (INF, 3.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-6")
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
