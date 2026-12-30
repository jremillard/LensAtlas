"""Zoom lens, 8 elements, 38.999 to 120.865 mm, f/5.42 to 12.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.05, 10.59, 8.657889),
    2: (7.08, 5.96, 24.022856),
    3: (11.8, 2.11, 52.623995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.28617e-05, -3.74137e-06, 1.90958e-07, 1.72012e-08, -7.71287e-10),
    11: (0.0, 0.000166371, 4.04733e-06, -1.14633e-06, 1.09538e-07, -3.09243e-09),
    13: (0.0, 2.52886e-05, -7.48358e-06, 3.9419e-07, -6.86191e-09, 4.68976e-11),
    14: (0.0, -0.000125627, -3.34252e-06, 1.26198e-07, -1.60792e-09, 9.54042e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-35.753, 1.1, 1.84666),  # 1
        (-58.685, 0.2, None),
        (18.954, 3.13, 1.497),
        (-175.01, d4, None),
        (-17.648, 1.0, 1.801),  # 5
        (26.484, 0.25, None),
        (12.283, 3.7, 1.60342),
        (-9.396, 1.0, 1.788),
        (-69.229, 0.2, None),
        (68.72, 2.53, 1.58313),  # 10
        (-12.673, 1.45, None),
        (INF, d12, None),
        (-61.346, 2.43, 1.58423),
        (-61.935, 3.99, None),
        (-9.2, 1.5, 1.741),  # 15
        (-43.582, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710935B2/example-1")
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
