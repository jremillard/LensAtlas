"""Zoom lens, 13 elements, 38.9904 to 154.0058 mm, f/4.05 to 11. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 4.4282, 3.1446, 16.8858, 9.1062),
    2: (12.6142, 2.4447, 5.1281, 8.985, 30.8789),
    3: (25.1214, 1.2621, 6.3107, 1.8869, 70.4949),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.11756e-05, -5.3809e-08, -1.35276e-09, 9.4562e-12),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (73.7417, 4.039, 1.48749),  # 1
        (-41.5811, 1.388, 1.86074),
        (-63.8257, d3, None),
        (-41.0313, 1.136, 1.79668),
        (21.9975, 0.884, None),  # 5
        (18.896, 3.155, 1.78472),
        (-125.8654, 1.01, None),
        (-21.0597, 1.136, 1.79668),
        (-222.7733, d9, None),
        (440.0524, 2.146, 1.5168),  # 10
        (-20.2051, d11, None),
        (INF, 2.272, None),
        (-44.701, 1.262, 1.58518),
        (-65.6383, 0.379, None),
        (27.9565, 3.408, 1.48749),  # 15
        (-15.0304, 1.262, 1.86074),
        (-24.8801, 2.019, None),
        (-26.1571, 1.641, 1.49108),
        (-21.9891, d19, None),
        (-63.2306, 3.155, 1.80458),  # 20
        (-22.5326, 0.252, None),
        (-53.6801, 1.262, 1.79668),
        (-215.3584, 4.291, None),
        (-15.1445, 1.515, 1.77279),
        (-832.1512, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781348A/embodiment-1")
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
