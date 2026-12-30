"""Zoom lens, 7 elements, 5.09 to 24.97 mm, f/3.49 to 7.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (11.29, 0.9, 4.03),
    2: (6.29, 15.44, 1.83),
    3: (0.32, 33.67, 0.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00124123, -1.88658e-05, 1.76166e-07),
    2: (-0.149, 0.000328576, 1.19173e-05, -4.0466e-07),
    5: (0.0, -0.000145448, 8.41788e-06, 1.74649e-07),
    6: (0.0, -7.60953e-05, 2.3668e-06, 4.22615e-07),
    8: (0.0, -0.00049446, -6.93478e-06, 0.0),
    9: (0.0, 0.000228491, 0.0, 0.0),
    14: (0.0, 0.000695504, -1.77725e-06, 0.0),
    15: (0.0, -0.000744516, 1.84347e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-9.238, 0.97, 1.57099),  # 1
        (10.198, 1.79, None),
        (INF, 7.0, 1.883),
        (INF, 0.3, None),
        (27.577, 1.65, 1.80486),  # 5
        (-248.615, d6, None),
        (INF, 0.7, None),
        (6.102, 2.35, 1.4971),
        (-19.452, 0.11, None),
        (11.396, 3.49, 1.76182),  # 10
        (26.986, 0.4, 1.84666),
        (4.483, d12, None),
        (12.551, 2.84, 1.4971),
        (-9.264, d14, None),
        (-20.0, 0.61, 1.5311),  # 15
        (-20.0, 0.35, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.2, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8587876B2/example-4")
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
