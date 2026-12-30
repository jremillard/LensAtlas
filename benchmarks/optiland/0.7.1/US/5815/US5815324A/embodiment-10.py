"""Zoom lens, embodiment 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (5.901, 14.02148),
    2: (3.702, 24.69149),
    3: (2.0, 38.09333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.00061174, 7.2822e-06, -1.1517e-06, 2.323e-08, -2.0122e-09, 1.7255e-10, 0.0),
    2: (0.0, 4.0939e-05, 5.2954e-07, 2.7879e-07, -1.5253e-08, -5.1615e-10, 4.6304e-11, 0.0),
    4: (0.0, 0.00016688, -1.2012e-06, 1.8079e-07, -1.8493e-09, -1.7535e-10, 2.146e-12, 6.0774e-14),
    5: (0.0, -7.1254e-05, 3.9805e-06, -1.9094e-07, 1.9794e-09, 4.9707e-11, -9.9695e-12, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-29.846, 7.116, 1.4931),  # 1
        (-7.534, 2.0, None),
        (INF, d3, None),
        (-15.132, 5.0, 1.62017),
        (-17.046, 3.4, None),  # 5
        (-8.0, 2.0, 1.70154),
        (-18.036, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815324A/embodiment-10")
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
