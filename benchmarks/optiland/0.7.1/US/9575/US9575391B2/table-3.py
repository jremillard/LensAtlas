"""Zoom lens, 21 elements, 24.3 to 294.99 mm, f/4.1 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d17, d26, d30, d37
    1: (2.23, 22.86, 20.48, 1.41, 17.58, 38.97492),
    2: (35.29, 1.23, 9.43, 6.22, 3.14, 98.53742),
    3: (86.36, 1.0, 1.0, 6.44, 1.0, 110.50851),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.15641e-05, -1.59405e-08, -1.70228e-10, 3.04762e-13),
    7: (0.0, 1.89375e-05, 1.10852e-07, -7.63747e-11, 1.49508e-12),
    8: (0.0, 2.71002e-06, 5.16814e-08, 2.767e-10, 7.67569e-13),
    26: (0.0, 5.01527e-06, -1.02262e-08, 1.27987e-11, -1.36611e-14),
    30: (0.0, -6.88605e-06, 6.23774e-10, 3.09305e-11, -1.47376e-13),
}  # fmt: skip


def rows(d5, d16, d17, d26, d30, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (191.882, 2.0, 1.883),  # 1
        (75.995, 8.76, 1.497),
        (-1228.861, 0.15, None),
        (76.799, 6.89, 1.59522),
        (799.157, d5, None),  # 5
        (INF, 1.6, 1.854),
        (21.496, 4.93, None),
        (405.002, 1.5, 1.7725),
        (57.464, 3.4, None),
        (-41.743, 1.2, 1.7725),  # 10
        (423.803, 3.85, 1.72047),
        (-33.472, 1.69, None),
        (-20.528, 1.2, 1.59522),
        (-65.604, 0.15, None),
        (511.857, 3.03, 1.85478),  # 15
        (-68.491, d16, None),
        (INF, d17, None),
        (INF, 0.0, None),
        (64.899, 5.2, 1.58913),
        (-78.082, 0.15, None),  # 20
        (90.708, 6.22, 1.56384),
        (-43.315, 1.5, 2.001),
        (-117.956, 0.15, None),
        (31.69, 1.5, 1.90366),
        (19.753, 9.51, 1.58313),  # 25
        (-120.893, d26, None),
        (-95.932, 1.1, 1.883),
        (44.658, 5.08, 1.84666),
        (-39.03, 1.1, 1.854),
        (41.088, d30, None),  # 30
        (33.917, 6.1, 1.59522),
        (-64.096, 0.15, None),
        (134.924, 1.3, 2.001),
        (17.819, 11.17, 1.60342),
        (-28.425, 0.73, None),  # 35
        (-23.591, 1.4, 1.883),
        (-56.257, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9575391B2/table-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
