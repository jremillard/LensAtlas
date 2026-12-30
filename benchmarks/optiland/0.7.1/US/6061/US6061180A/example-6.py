"""Zoom lens, 16 elements, 28.61 to 131.97 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d16, d19, d22, d28
    1: (2.5, 20.5, 1.0, 2.0, 9.0, 40.530727),
    2: (20.0, 10.53, 1.86, 5.75, 5.25, 49.652863),
    3: (37.5, 1.98, 2.96, 9.51, 1.49, 57.105804),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -5.80516e-06, -1.37535e-08, -1.64741e-10, 1.51766e-12),
    24: (0.0, 4.755e-07, 6.23518e-09, -6.87173e-11, 1.30172e-13),
}  # fmt: skip


def rows(d5, d13, d16, d19, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (181.129, 2.5, 1.84666),  # 1
        (69.891, 9.0, 1.6968),
        (-1273.718, 0.2, None),
        (51.589, 6.0, 1.713),
        (116.063, d5, None),  # 5
        (81.082, 1.2, 1.83481),
        (16.584, 7.2, None),
        (-66.656, 1.1, 1.804),
        (83.144, 0.2, None),
        (28.566, 5.5, 1.84666),  # 10
        (-46.46, 0.6, None),
        (-36.702, 1.1, 1.83481),
        (56.652, d13, None),
        (30.396, 1.0, 1.834),
        (18.492, 3.8, 1.58313),  # 15
        (-61.692, d16, None),
        (27.503, 3.9, 1.51742),
        (-22.583, 1.0, 1.84666),
        (-70.882, d19, None),
        (-35.318, 2.6, 1.84666),  # 20
        (-14.816, 1.0, 1.8061),
        (77.541, d22, None),
        (84.977, 6.2, 1.6968),
        (-25.721, 0.2, None),
        (72.612, 2.8, 1.60311),  # 25
        (-329.634, 4.4, None),
        (-20.431, 2.0, 1.84666),
        (-46.594, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061180A/example-6")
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
