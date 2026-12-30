"""Projection television lens with a thin correction lens, 6 lenses, f = 104.8 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10
    1: (36.4,),
    2: (35.55,),
    3: (37.3,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -2.355e-07, -1.505e-10, 7.536e-14, -3.857e-17, 9.174e-21, -1.059e-24),
    2: (0.0, 1.469e-07, -1.695e-11, 3.153e-14, 5.873e-18, -7.355e-21, 1.92e-24),
    9: (0.0, 2.639e-07, 4.973e-10, -8.879e-14, 4.487e-17, -1.095e-20, -1.734e-24),
    10: (0.0, 8.827e-07, 4.826e-10, 6.637e-15, -8.763e-18, 2.104e-20, -6.838e-24),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (90.401, 17.0, 1.491),  # 1
        (551.71, 15.937, None),
        (-148.32, 6.0, 1.62),
        (100.99, 0.3, None),
        (102.822, 30.0, 1.517),  # 5
        (-134.365, 0.2, None),
        (85.085, 24.5, 1.517),
        (-309.659, 25.369, None),
        (-155.451, 9.0, 1.491),
        (-112.107, d10, None),  # 10
        (-57.391, 4.0, 1.62),
        (INF, 3.285598, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-7")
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
