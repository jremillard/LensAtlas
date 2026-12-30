"""Zoom lens, 7 elements, 39.33 to 120.62 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (11.98, 7.685425),
    2: (5.55, 30.61076),
    3: (1.86, 70.99185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.5507e-05, -4.7376e-07, 4.5431e-10, -2.0517e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.2412, 2.2, 1.6223),  # 1
        (103.1206, 1.531, None),
        (-17.9651, 1.404, 1.834),
        (22.61, 5.5674, 1.48749),
        (-17.725, 1.181, None),  # 5
        (32.3186, 1.0, 1.834),
        (14.2711, 3.5854, 1.60342),
        (-21.4113, 1.0, None),
        (INF, d9, None),
        (635.4266, 1.8213, 1.52542),  # 10
        (322.6434, 8.3558, None),
        (-10.5039, 1.5, 1.7725),
        (-29.3897, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6608970B1/embodiment-6")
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
