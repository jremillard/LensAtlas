"""Zoom lens, 5 elements, 36.5 to 67.5 mm, f/5.57 to 10.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.31, 8.079717),
    2: (7.13, 21.442771),
    3: (3.3, 39.71793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-99.9238, 3.80295e-05, -1.9372e-06, 2.70973e-08, -2.32908e-10),
    4: (418.123, -3.50573e-05, 2.29666e-06, -2.55234e-08, 1.76102e-10),
    7: (52.634, 9.69222e-05, 1.24697e-06, -2.05866e-08, 3.11881e-10),
    8: (-23.4329, -2.39101e-06, 3.61704e-07, -1.52093e-08, 1.43974e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (44.77, 2.5, 1.525),  # 1
        (-48.668, 0.35, None),
        (-23.858, 1.5, 1.583),
        (190.892, 4.2, None),
        (101.042, 2.5, 1.51633),  # 5
        (-13.799, d6, None),
        (-63.191, 2.5, 1.497),
        (-64.448, 6.24, None),
        (-9.549, 1.5, 1.6968),
        (-20.316, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404562B1/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
