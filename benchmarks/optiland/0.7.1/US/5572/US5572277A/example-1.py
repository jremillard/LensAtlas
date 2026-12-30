"""Zoom lens, 14 elements, 4 to 38.8 mm, f/1.8 to 2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d24
    1: (0.8, 12.562, 6.712, 0.801, 1.357, 1.27),
    2: (16.143, 5.414, 3.282, 2.203, 3.385, 1.27),
    3: (25.223, 1.86, 1.852, 5.889, 1.13, 1.27),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.0001672, -1.4393e-06),
    17: (0.0, -0.00066806, -4.1146e-06),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (38.7998, 1.0, 1.84666),  # 1
        (25.2433, 5.563, 1.60311),
        (129.0188, 0.15, None),
        (28.5316, 3.5166, 1.60311),
        (90.8401, d5, None),  # 5
        (71.8525, 0.8, 1.6968),
        (6.1802, 4.0886, None),
        (-65.4944, 0.8, 1.48749),
        (6.1694, 2.2396, 1.80518),
        (9.6531, d10, None),  # 10
        (INF, d11, None),
        (8.5843, 2.8787, 1.66524),
        (-698.1691, 0.5, None),
        (11.0026, 1.0, 1.84666),
        (5.3377, 4.5348, 1.48749),  # 15
        (-19.2158, d16, None),
        (19.4525, 1.5, 1.48749),
        (16.8369, d18, None),
        (INF, 0.77, 1.54771),
        (INF, 1.6, 1.5242),  # 20
        (INF, 1.86, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.48749),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572277A/example-1")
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
