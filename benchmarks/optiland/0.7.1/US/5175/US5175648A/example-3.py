"""Zoom lens, 9 elements, 29.11 to 78.25 mm, f/3.28 to 7.49. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d17
    1: (13.43, 8.56, 10.76),
    2: (6.42, 5.24, 25.01),
    3: (0.6, 3.5, 45.05),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.973573, 7.39608e-05, 2.07611e-07),
    12: (1.3831, 4.79295e-05, 3.54289e-07),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-41.868, 1.3, 1.8061),  # 1
        (18.403, 1.31, None),
        (21.8, 4.8, 1.71736),
        (-122.85, d4, None),
        (18.262, 2.5, 1.65844),  # 5
        (45.978, 1.32, None),
        (38.608, 1.2, 1.492),
        (817.758, 0.5, None),
        (100.341, 1.0, 1.72825),
        (14.183, 6.0, 1.48749),  # 10
        (-18.002, d11, None),
        (-85.035, 1.2, 1.492),
        (-244.964, 2.64, None),
        (-491.355, 4.0, 1.76182),
        (-27.053, 2.92, None),  # 15
        (-12.273, 1.2, 1.7725),
        (106.435, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-3")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
