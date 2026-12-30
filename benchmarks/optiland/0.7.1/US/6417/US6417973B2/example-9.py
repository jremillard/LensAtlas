"""Zoom lens, 8 elements, 5.099 to 14.91 mm, f/2.67 to 4.524. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d13, d15, d20
    1: (11.75854, 3.55591, 1.0, 1.202422),
    2: (4.46115, 4.48388, 3.41211, 1.208377),
    3: (1.5, 14.0443, 1.0, 1.201546),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.0012756, 8.5469e-05, -2.1534e-05),
    12: (0.0, 0.00091402, -0.00034104, 7.3193e-05),
}  # fmt: skip


def rows(d7, d13, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.7272, 1.7, 1.741),  # 1
        (25.6361, 0.2, None),
        (10.1939, 0.7, 1.834),
        (3.9946, 2.6, None),
        (-13.0723, 0.7, 1.51633),  # 5
        (4.584, 2.4, 1.801),
        (18.7848, d7, None),
        (INF, 0.8, None),
        (3.4629, 1.9988, 1.8061),
        (9.4, 0.5, 1.84666),  # 10
        (2.6853, 1.0, None),
        (6.7541, 1.5384, 1.6935),
        (-20.9589, d13, None),
        (92.5426, 1.7, 1.48749),
        (-17.7158, d15, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-9")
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
