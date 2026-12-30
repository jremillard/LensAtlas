"""Zoom lens, 11 elements, 6.40915 to 62.69793 mm, f/2.8208 to 3.6062. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19
    1: (0.85, 23.58986, 5.09982, 4.21061, 4.87978),
    2: (12.96298, 11.47702, 1.00367, 5.42628, 7.76015),
    3: (22.2392, 2.2, 0.8, 10.93454, 2.45592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.9581, 6.6273e-05, 8.7196e-08, 9.1629e-09, 0.0),
    18: (0.0024, -0.00028817, -2.2988e-06, 7.3987e-08, -1.0293e-08),
    19: (29.8553, -0.00025748, -6.0606e-06, 2.7124e-07, -9.3226e-09),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (45.031, 1.8, 1.84666),  # 1
        (29.3095, 6.7, 1.48749),
        (-290.1414, 0.1, None),
        (25.4602, 4.1, 1.618),
        (80.9817, d5, None),  # 5
        (89.318, 1.1, 1.883),
        (8.1133, 4.3, None),
        (-20.1431, 0.85, 1.51742),
        (10.5087, 3.2, 1.84666),
        (82.7409, d10, None),  # 10
        (INF, d11, None),
        (7.2892, 3.0, 1.58913),
        (-13.1265, 0.7, 1.801),
        (-23.1377, 0.15, None),
        (7.8765, 2.2, 1.497),  # 15
        (-63.5402, 0.7, 1.834),
        (4.7903, d17, None),
        (12.378, 2.7, 1.58913),
        (-35.0895, d19, None),
        (INF, 1.2, 1.51633),  # 20
        (INF, 1.1, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2005, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-3")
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
