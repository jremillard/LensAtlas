"""Projection zoom lens, 13 elements, 14 to 17.08 mm, f/1.63 to 1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.7  # no value depends on it

POSITIONS = {  # d10, d14, d18, d25, d29
    1: (15.75, 1.91, 14.93, 1.0, -0.03986687),
    2: (11.91, 2.99, 14.31, 4.39, -0.07485029),
    3: (8.14, 4.34, 12.85, 8.26, -0.1096163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-16.509394, 5.109214e-05, -1.177237e-07, 2.467183e-10, -3.375921e-13, 2.795678e-16, -9.641889e-20),
    4: (-68.411162, 6.70824e-05, -1.34481e-07, 2.867155e-10, -4.646286e-13, 6.840195e-16, -5.411548e-19),
}  # fmt: skip


def rows(d10, d14, d18, d25, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (INF, 2.0, 1.524),  # 1
        (INF, 1.5, None),
        (-36.855, 5.0, 1.491),
        (-72.883, 7.88, None),
        (115.246, 1.8, 1.6398),  # 5
        (18.467, 9.09, None),
        (-43.42, 1.6, 1.4875),
        (118.859, 2.45, None),
        (120.934, 3.42, 1.8467),
        (-98.434, d10, None),  # 10
        (216.142, 2.64, 1.4875),
        (-115.455, 0.3, None),
        (28.343, 5.04, 1.713),
        (-186.288, d14, None),
        (-196.959, 1.2, 1.603),  # 15
        (20.414, 1.99, None),
        (68.664, 2.46, 1.7495),
        (-670.398, d18, None),
        (-309.68, 1.2, 1.8467),
        (41.768, 0.79, None),  # 20
        (93.089, 8.65, 1.497),
        (-13.38, 1.4, 1.834),
        (-29.009, 0.3, None),
        (-176.416, 6.68, 1.4875),
        (-21.869, d25, None),  # 25
        (44.732, 4.74, 1.713),
        (-306.885, 15.5, None),
        (INF, 24.1, 1.5163),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8213091B2/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
