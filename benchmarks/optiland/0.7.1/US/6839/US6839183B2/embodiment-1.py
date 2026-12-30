"""Wide zoom lens for a digital camera, 4.32-10.3 mm, f/2.80, embodiment 1. Optiland 0.7.1.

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
    1: (13.97, 1.44, 3.152, 0.9999971),
    2: (6.47, 4.74, 3.021, 1.000307),
    3: (1.57, 10.05, 2.652, 1.000237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00101786, -4.34496e-05, 2.94761e-06, -2.24518e-07, -4.09229e-09, 8.81736e-10, -3.03727e-11, 1.79123e-13),
    8: (0.0, -0.000284067, -7.82054e-06, 2.21489e-07, -2.28864e-08, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000501081, 2.38233e-05, -1.25684e-06, 9.83467e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000240056, 2.96949e-05, -2.79945e-06, 9.56076e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (53.154, 1.0, 1.7725),  # 1
        (7.88, 0.99, None),
        (13.645, 1.0, 1.7433),
        (4.995, 1.74, None),
        (10.39, 2.42, 1.74077),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (5.23, 3.03, 1.72342),
        (-16.254, 0.22, None),
        (-12.979, 0.8, 1.80518),  # 10
        (4.615, 0.41, None),
        (6.515, 2.8, 1.5168),
        (-11.233, d13, None),
        (13.372, 1.78, 1.48749),
        (-259.384, d15, None),  # 15
        (INF, 3.25, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6839183B2/embodiment-1")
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
