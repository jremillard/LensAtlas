"""Zoom lens, 4 elements, 24.6 to 68.2 mm, f/5.74 to 10.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (11.505, 4.89867),
    2: (5.757, 19.367885),
    3: (1.96, 45.863402),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.2877e-05, 9.9746e-06, -3.7907e-07, 1.0436e-08, -1.195e-10, 0.0),
    2: (0.0, 0.00015894, 6.1193e-06, 1.2874e-07, -1.0626e-08, 2.6255e-10, 0.0),
    6: (0.0, 0.00013642, -6.7926e-06, 7.2347e-07, -2.8886e-08, 4.8278e-10, -2.7461e-12),
    7: (0.0, -2.3682e-05, 2.5515e-06, -9.9089e-08, 4.4368e-09, -1.4849e-10, 1.5762e-12),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-19.304, 2.0, 1.84506),  # 1
        (-29.139, 4.369, None),
        (53.726, 2.9, 1.48749),
        (-10.053, 1.0, None),
        (INF, d5, None),  # 5
        (-79.446, 2.9, 1.5251),
        (-19.848, 3.0, None),
        (-8.81, 0.8, 1.7725),
        (-79.956, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999331A/embodiment-5")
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
