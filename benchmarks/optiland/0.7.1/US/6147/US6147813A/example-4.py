"""Telephoto lens, 3 elements, 28 to 52.63 mm, f/6.73 to 12.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (22.5567, 5.147297),
    2: (16.1664, 18.332507),
    3: (12.0877, 34.153743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0, -0.000119981, 6.79573e-06, 1.95571e-06, -1.11746e-07),
    2: (-30.0, 0.000370154, 2.60993e-05, 7.06261e-06, -4.28441e-08),
    3: (-20.0, -0.000413298, -1.1006e-05, 8.22929e-06, -1.8046e-07),
    4: (0.192031, -0.000240194, -7.7286e-06, -6.0101e-07, 2.75109e-08),
    5: (-1.032804, -6.47806e-05, -6.1264e-07, 8.17107e-09, -4.6354e-11),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-13.8628, 1.79176, 1.745816),  # 1
        (2644.19, 0.637172, None),
        (79.7756, 3.0, 1.487),
        (-6.35765, d4, None),
        (-13.9, 1.0, 1.514065),  # 5
        (-3428.52, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-4")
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
