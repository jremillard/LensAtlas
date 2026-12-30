"""Zoom lens, 9 elements, 6.562 to 19 mm, f/2.03 to 2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d8, d9, d14, d16
    1: (1.0, 12.07, 7.83, 1.29, 5.963088),
    2: (7.09, 5.98, 4.88, 3.19, 6.998788),
    3: (11.56, 1.5, 1.35, 4.54, 9.198519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -8.42531e-05, -1.06102e-06, 4.82414e-08, -7.21004e-10),
    15: (0.0, -0.000153723, 8.03934e-06, -4.64104e-07, 9.96594e-09),
}  # fmt: skip


def rows(d3, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (27.565, 1.8, 1.84666),  # 1
        (22.25, 5.28, 1.6968),
        (146.29, d3, None),
        (33.155, 1.2, 1.84666),
        (7.643, 5.94, None),  # 5
        (-32.864, 0.95, 1.58913),
        (9.442, 5.0, 1.84666),
        (72.713, d8, None),
        (INF, d9, None),
        (13.995, 4.65, 1.58913),  # 10
        (-26.315, 0.2, None),
        (11.896, 5.0, 1.7725),
        (-19.763, 0.9, 1.80518),
        (7.049, d14, None),
        (12.657, 5.0, 1.58913),  # 15
        (-36.523, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-15")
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
