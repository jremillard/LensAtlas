"""Zoom lens, 9 elements, 5.98 to 16.89 mm, f/2.82 to 4.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (18.67, 4.39, 3.741, 0.9996463),
    2: (8.19, 10.26, 3.094, 0.9999133),
    3: (1.5, 18.59, 3.12, 0.9998862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000351459, -8.1358e-06, 4.08027e-07, -2.24087e-08, 4.71948e-10, -8.86171e-13, -1.42043e-13, 1.59011e-15),
    8: (0.0, -7.63659e-05, 6.37036e-07, -1.16821e-07, 3.7407e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000100867, 2.91679e-07, -3.63439e-07, 9.13541e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -3.89759e-05, 5.94128e-06, -2.5975e-07, 4.43344e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (57.661, 1.2, 1.8042),  # 1
        (9.772, 1.42, None),
        (18.132, 1.2, 1.8061),
        (7.275, 2.98, None),
        (15.576, 2.55, 1.76182),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (9.421, 1.76, 1.8061),
        (30.094, 0.66, None),
        (7.615, 1.26, 1.84666),  # 10
        (4.733, 2.6, 1.48749),
        (14.515, 0.8, 1.76182),
        (6.136, 0.47, None),
        (15.688, 1.62, 1.5168),
        (-26.089, d15, None),  # 15
        (17.208, 1.95, 1.58913),
        (639.864, d17, None),
        (INF, 1.98, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-12")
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
