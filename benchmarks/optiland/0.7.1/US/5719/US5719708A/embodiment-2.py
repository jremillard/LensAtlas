"""Zoom lens, 13 elements, 8.994 to 71.51 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d18, d25
    1: (1.5, 32.4969, 8.6539, 9.432211),
    2: (19.176, 14.8189, 5.2209, 12.868376),
    3: (31.9687, 2.0017, 9.4008, 8.694032),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -7.3387e-05, -2.9033e-08, 5.7428e-09),
    11: (0.0, -5.3619e-05, 1.3503e-07, 8.0688e-09),
    13: (0.0, -2.2486e-05, -4.2657e-08, 4.8546e-10),
    19: (0.0, -0.00010085, -2.2825e-07, -3.6735e-09),
}  # fmt: skip


def rows(d5, d11, d18, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (62.7632, 1.8, 1.85504),  # 1
        (39.9288, 5.3, 1.6052),
        (-342.5121, 0.1, None),
        (36.3601, 3.8, 1.4572),
        (110.0863, d5, None),  # 5
        (62.3452, 1.0, 1.62032),
        (13.8384, 4.4, None),
        (-20.7967, 1.0, 1.62032),
        (16.5809, 0.2, None),
        (14.0319, 2.4, 1.84281),  # 10
        (27.1111, d11, None),
        (INF, 1.0, None),
        (15.5365, 1.8, 1.62032),
        (375.2226, 0.1, None),
        (10.9958, 2.8, 1.6052),  # 15
        (47.2402, 0.9399, None),
        (87.5857, 0.8, 1.65258),
        (8.6354, d18, None),
        (28.6587, 2.0585, 1.65425),
        (12074.835, 0.8, 1.63004),  # 20
        (23.7854, 0.1, None),
        (14.9214, 5.8256, 1.62032),
        (-25.8534, 0.1, None),
        (16.5497, 1.8, 1.63004),
        (11.4178, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5719708A/embodiment-2")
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
