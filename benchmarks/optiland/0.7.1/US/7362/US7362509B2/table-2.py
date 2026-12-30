"""Zoom lens, 6 elements, 4.98 to 13.45 mm, f/3.24 to 5.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (9.95, 5.862, 0.500404),
    2: (3.435, 9.368, 0.500299),
    3: (1.022, 12.874, 0.500203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.607, 0.000406161, 9.79381e-06, -4.80235e-08, 1.09813e-09, -4.24872e-09),
    5: (0.1, -0.000810788, -2.86943e-05, -1.58529e-06, -7.43342e-08, 0.0),
    11: (0.0, 0.000198062, 5.20873e-06, 2.156492e-07, 5.21528e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.782, 1.3, 1.8047),  # 1
        (3.542, 1.6, None),
        (5.939, 1.4, 1.84666),
        (10.737, d4, None),
        (6.027, 1.3, 1.48419),  # 5
        (-22.61, 0.15, None),
        (3.524, 1.2, 1.60342),
        (10.1, 0.55, 1.84666),
        (2.889, 0.9, None),
        (13.393, 1.3, 1.5145),  # 10
        (-10.678, d11, None),
        (INF, 0.8, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7362509B2/table-2")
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
