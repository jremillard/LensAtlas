"""Projection television lens, 8 lenses, f = 224.91 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.501775, -7.20318e-09, 2.55887e-12, 4.93617e-16, -4.01591e-20),
    4: (-3.694813, 2.56139e-08, 2.99889e-12, 6.98495e-16, -5.26378e-20),
    12: (5.0, -3.0129e-07, -2.17093e-11, 5.07382e-16, -2.32243e-19),
    13: (-0.906433, -2.49412e-07, -2.56663e-11, 8.50366e-16, -1.29793e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (173.14426, 35.0, 1.59149),  # 1
    (775.36441, 2.205591, None),
    (285.46023, 12.0, 1.49413),
    (458.48797, 24.169502, None),
    (-4040.5285, 7.36588, 1.62421),  # 5
    (149.69856, 31.93028, None),
    (197.73486, 43.502258, 1.59149),
    (-269.39004, 7.36588, 1.62421),
    (1401.66566, 9.827972, None),
    (291.8282, 45.0, 1.59149),  # 10
    (-314.5541, 90.922822, None),
    (-1368.75226, 12.95423, 1.49413),
    (-875.33705, 35.56828, None),
    (-120.2203, 6.388897, 1.62421),
    (INF, 15.0, 1.40186),  # 15
    (INF, 11.0, 1.53968),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5404246A/table-10")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
