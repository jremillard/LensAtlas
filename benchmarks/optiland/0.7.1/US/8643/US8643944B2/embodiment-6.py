"""Infrared zoom lens, 4 elements, 14.03 to 55.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (12.081, 30.889, 15.605, 1.982, 17.996),
    2: (30.974, 11.996, 16.016, 1.571, 17.996),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-4.2575, 1.82507e-07, 9.3197e-12),
    3: (99.9996, -5.72079e-05, 3.30036e-07),
    4: (8.713, -8.24073e-05, 3.02849e-07),
    5: (-4.5518, 3.99116e-05, -3.12325e-07),
    6: (2.4914, -1.85825e-05, -4.18752e-07),
    8: (80.1133, 1.10403e-06, -3.22377e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (158.1946, d2, None),
        (-557.5081, 2.0, 4.0032),
        (41.2942, d4, None),
        (23.2701, 3.0, 4.0032),  # 5
        (26.866, d6, None),
        (49.0, 3.0, 4.0032),
        (127.0103, d8, None),
        (INF, 1.0, 4.0032),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
