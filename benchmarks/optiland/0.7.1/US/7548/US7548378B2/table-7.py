"""Zoom projection lens, 15 elements, 15.87 to 30.68 mm, f/2.29 to 3.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d10, d14, d25, d29
    1: (1.42, 6.56, 24.05, 34.0, 0.5009184),
    2: (6.68, 4.92, 11.05, 43.37, 0.5062202),
    3: (4.16, 3.63, 0.79, 57.44, 0.5036634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -4.93597e-05, -4.83959e-08, -5.09728e-09, 4.27287e-11, -2.54567e-13),
    19: (9.42163, -4.22696e-05, -3.11275e-08, 1.64834e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d14, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (109.982, 2.2, 1.5168),  # 1
        (INF, d2, None),
        (68.43, 2.0, 1.8061),
        (12.5, 5.65, None),
        (-37.456, 1.5, 1.834),  # 5
        (51.23, 4.91, 1.58144),
        (-22.203, 1.92, 1.8042),
        (-172.153, 0.2, None),
        (80.189, 3.45, 1.69895),
        (-34.385, d10, None),  # 10
        (-15.385, 1.4, 1.58913),
        (-26.822, 0.2, None),
        (-1283.591, 1.94, 1.834),
        (-71.506, d14, None),
        (32.226, 4.87, 1.497),  # 15
        (-75.511, 0.2, None),
        (25.156, 2.5, 1.48749),
        (36.495, 12.02, None),
        (-97.372, 2.0, 1.58913),
        (-91.731, 1.0, None),  # 20
        (-48.39, 1.4, 1.8061),
        (28.747, 5.8, 1.497),
        (-31.122, 1.0, None),
        (-57.378, 4.0, 1.48749),
        (-20.173, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-7")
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
