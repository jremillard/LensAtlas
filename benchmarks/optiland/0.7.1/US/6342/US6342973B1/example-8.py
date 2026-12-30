"""Zoom lens, 10 elements, 2.3706 to 22.4075 mm, f/1.7 to 2.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.12  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.725, 8.9435, 3.9868, 4.5312, 1.188931),
    2: (7.7405, 1.928, 1.1666, 7.3514, 1.193702),
    3: (8.7685, 0.9, 1.7846, 6.7334, 1.178348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.8548e-05, -1.965e-07, -1.2307e-08, 2.6566e-10),
    11: (0.0, -0.00031362, 2.2597e-06, -5.3882e-06, 4.3755e-07),
    14: (0.0, -0.0012259, 2.8396e-05, -2.7403e-06, 8.2012e-08),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (200.0, 0.85, 1.84666),  # 1
        (20.9681, 2.409, 1.58913),
        (-24.9611, 0.2, None),
        (9.6082, 1.7884, 1.6935),
        (27.5686, d5, None),  # 5
        (14.8688, 0.6, 1.883),
        (3.609, 1.5608, None),
        (-3.9025, 0.6, 1.7725),
        (4.2076, 1.23, 1.84666),
        (-63.6815, d10, None),  # 10
        (10.3199, 1.1243, 1.58313),
        (-23.9622, 2.2, None),
        (INF, d13, None),
        (8.09, 1.0337, 1.58313),
        (INF, 0.6, 1.84666),  # 15
        (6.6961, 1.837, 1.6968),
        (-8.5986, d17, None),
        (INF, 1.2, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-8")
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
