"""Projection television lens with a thin correction lens, 6 lenses, f = 105 mm. Optiland 0.7.1.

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
    1: (40.52,),
    2: (39.53,),
    3: (38.83,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.719e-07, -2.179e-10, 1.418e-13, -6.286e-17, 1.324e-20, -9.909e-25),
    2: (0.0, 2.117e-07, -4.171e-11, 4.646e-14, 1.583e-17, -1.45e-20, 3.482e-24),
    9: (0.0, 2.25e-07, 4.005e-10, -3.712e-14, 6.671e-17, -1.314e-20, -1.611e-24),
    10: (0.0, 7.114e-07, 4.129e-10, 6.262e-15, 1.164e-17, 3.025e-20, -9.399e-24),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (89.851, 16.0, 1.491),  # 1
        (452.287, 15.205, None),
        (-141.472, 5.0, 1.62),
        (111.221, 1.2, None),
        (113.348, 32.5, 1.517),  # 5
        (-113.348, 0.2, None),
        (84.35, 25.0, 1.517),
        (-1933.295, 21.747, None),
        (-205.505, 9.0, 1.491),
        (-112.793, d10, None),  # 10
        (-57.034, 5.5, 1.62),
        (INF, 3.365078, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-6")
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
