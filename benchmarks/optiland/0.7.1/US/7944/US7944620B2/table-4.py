"""Zoom lens, 8 elements, 3 to 11.2 mm, f/1.3 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d9, d17
    1: (10.1546, 10.2358, 5.44702),
    2: (1.5, 4.5436, 11.13101),
    3: (2.8306, 0.5, 15.15915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -6.0401e-05, -2.0018e-06, 5.2062e-08, -3.5733e-09),
    11: (0.0, 0.0003, 1.0038e-06, -7.8727e-08, -1.545e-09),
}  # fmt: skip


def rows(d6, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (26.08, 1.0, 1.834),  # 1
        (5.62, 4.0909, None),
        (-19.18, 1.0, 1.804),
        (22.12, 0.1, None),
        (14.42, 2.1652, 1.9229),  # 5
        (INF, d6, None),
        (INF, 0.175, 1.5168),
        (INF, 0.0, None),
        (INF, d9, None),
        (10.32, 2.6204, 1.6899),  # 10
        (-63.98, 0.1, None),
        (15.47, 1.0, 1.8467),
        (7.26, 4.1, 1.6968),
        (-16.93, 0.1, None),
        (21.09, 1.2726, 1.834),  # 15
        (4.0, 2.9754, 1.4875),
        (23.19, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7944620B2/table-4")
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
