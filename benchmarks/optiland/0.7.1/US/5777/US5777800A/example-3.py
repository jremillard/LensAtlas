"""Zoom lens, 5 elements, 39.2 to 106.9 mm, f/3.7 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.49, 8.158994),
    2: (9.3, 32.145063),
    3: (4.3, 72.082639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.91122, -5.6656e-05, -9.7061e-07, -4.6257e-09, 0.0, 0.0),
    4: (0.30361, 1.1365e-05, -7.0899e-07, -2.1974e-10, 0.0, 0.0),
    7: (-0.93396, 5.1969e-05, 1.3581e-07, 1.6289e-09, -2.2552e-11, 1.8609e-13),
    8: (0.00035115, -2.7714e-07, -2.8e-08, -4.8353e-10, -4.9531e-12, -3.5276e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.2, 1.84666),  # 1
        (79.248, 1.2, None),
        (21.137, 2.0, 1.583),
        (20.401, 5.16, None),
        (77.795, 6.0, 1.51633),  # 5
        (-14.407, d6, None),
        (-35.549, 3.4, 1.497),
        (-23.052, 4.95, None),
        (-11.141, 1.5, 1.713),
        (-38.735, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-3")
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
