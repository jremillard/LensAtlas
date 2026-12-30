"""Zoom lens with image stabilization, 11 elements, 1 to 9.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24
    1: (0.06, 3.14, 1.21, 0.9207179),
    2: (2.09, 1.11, 0.52, 1.615565),
    3: (2.95, 0.24, 1.24, 0.9144604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00013061, 0.0, 0.0, 0.0),
    16: (3.28859, -0.0549762, -0.00359539, -0.0155306, -0.00702882),
}  # fmt: skip


def rows(d8, d14, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.2659, 1.58313),  # 1
        (INF, 0.31, None),
        (6.0147, 0.2347, 1.80518),
        (3.0324, 1.0168, 1.62299),
        (19.2651, 0.0313, None),  # 5
        (3.8372, 0.5632, 1.7725),
        (12.5147, 0.3, None),
        (INF, d8, None),
        (10.0075, 0.1095, 1.7725),
        (1.1435, 0.369, None),  # 10
        (-2.7546, 0.1095, 1.6968),
        (1.5688, 0.1721, None),
        (1.9369, 0.2659, 1.84666),
        (9.5147, d14, None),
        (INF, 0.1721, None),  # 15
        (2.3914, 0.438, 1.58313),
        (-7.7627, d17, None),
        (2.3759, 0.0939, 1.84666),
        (1.1838, 0.4693, 1.51633),
        (-16.2041, 0.0235, None),  # 20
        (-208.7752, 0.2659, 1.60311),
        (-3.6652, 0.6257, None),
        (INF, 0.7822, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5521758A/example-3")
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
