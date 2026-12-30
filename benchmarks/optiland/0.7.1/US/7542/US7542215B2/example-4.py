"""Zoom lens, 5 elements, 5.9 to 16.1 mm, f/3 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.88304, 6.71112, 2.219503),
    2: (5.98559, 9.27231, 2.219431),
    3: (0.67974, 13.96783, 2.219252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7139, 0.00032225, 9.3862e-08, 1.7764e-07, -2.1149e-09),
    6: (-100.0, 0.00178, 1.0296e-05, -3.0951e-06, -8.7885e-08),
    10: (-1.7543, -0.00065532, -2.1564e-05, 1.1368e-05, 8.707e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (39.1754, 0.8, 1.85135),  # 1
        (4.9052, 1.4855, None),
        (7.5398, 1.55, 1.84666),
        (16.691, d4, None),
        (4.8144, 1.8, 1.5917),  # 5
        (-85.3335, 0.1, None),
        (30.0, 2.0939, 1.84666),
        (5.7, 0.4, None),
        (-74.8182, 1.0, 1.6935),
        (-7.1904, d10, None),  # 10
        (INF, 0.6, 1.5168),
        (INF, 0.4, None),
        (INF, 0.5, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7542215B2/example-4")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
