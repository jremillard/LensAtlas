"""Zoom lens, 8 elements, 40.1 to 5.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (23.021, 1.4, 6.5, 1.7, 1.458438),
    2: (18.095, 6.326, 2.872, 5.328, 1.459021),
    3: (1.2, 23.221, 4.142, 4.058, 1.46116),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00026043, 4.5238e-06, -1.1001e-07, 6.7972e-09),
    17: (0.0, 0.00047755, -2.2523e-08, 3.455e-07, -1.5381e-08),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (23.421, 1.2, 1.8335),  # 1
        (15.69, 1.0, None),
        (17.075, 3.6, 1.7725),
        (613.828, d4, None),
        (-81.057, 1.0, 1.7725),  # 5
        (6.056, 2.4, None),
        (16.019, 1.9, 1.8335),
        (31.512, d8, None),
        (INF, d9, None),
        (16.062, 2.7, 1.7725),  # 10
        (-43.357, 0.1, None),
        (9.345, 2.7, 1.713),
        (21.779, 0.8, None),
        (-51.114, 1.1, 1.8335),
        (12.093, 1.5, None),  # 15
        (-72.833, 3.0, 1.64),
        (-10.16, d17, None),
        (INF, 4.84, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5268793A/embodiment-4")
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
