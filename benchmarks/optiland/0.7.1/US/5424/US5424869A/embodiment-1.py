"""Zoom lens, 10 elements, 5.3 to 30.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 16.52, 2.57, 3.519, 3.0),
    2: (10.5, 7.02, 1.207, 4.882, 3.0),
    3: (14.92, 2.6, 2.946, 3.143, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.0002, -7.9e-05, 8.1e-06, -5.6e-07),
    12: (0.0, 0.00044, 7.5e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (32.36, 1.0, 1.71736),  # 1
        (14.94, 5.76, 1.51823),
        (248.6, 0.25, None),
        (15.27, 4.26, 1.492),
        (81.18, d5, None),  # 5
        (94.84, 1.3, 1.492),
        (4.05, 3.17, None),
        (-11.76, 0.7, 1.6727),
        (5.8, 2.37, 1.84666),
        (-143.6, d10, None),  # 10
        (8.98, 2.26, 1.492),
        (-31.65, d12, None),
        (23.17, 0.7, 1.84666),
        (5.78, 3.1, 1.6779),
        (-14.87, d15, None),  # 15
        (INF, 4.6, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424869A/embodiment-1")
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
