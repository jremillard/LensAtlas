"""Zoom lens, 5 elements, 3.5 to 12.7 mm, f/3.11 to 5.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (17.60255, 5.91156, 0.052883),
    2: (4.39471, 9.10356, 0.052818),
    3: (0.06142, 12.90356, 0.05275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.91, 0.00026564, -2.3817e-06, -1.0604e-07, 1.8327e-09),
    5: (-2.2552, 0.0043308, -0.00011318, 3.9928e-06, 4.222e-08),
    6: (6.062, -3.3172e-05, 8.4789e-05, 1.7734e-06, -1.8999e-06),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (101.1102, 0.912, 1.85135),  # 1
        (4.2784, 2.112, None),
        (9.4772, 2.0, 1.808095),
        (49.5757, d4, None),
        (3.4894, 1.8, 1.58913),  # 5
        (-32.6621, 0.3, None),
        (8.7985, 0.84, 1.84666),
        (2.9115, 0.5, None),
        (7.9621, 1.1, 1.548141),
        (-22.8424, d10, None),  # 10
        (INF, 0.4, 1.54437),
        (INF, 0.365, None),
        (INF, 0.4, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7667900B2/example-4")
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
