"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (9.911, 0.994, 6.767),
    2: (5.247, 5.994, 6.431),
    3: (1.008, 10.373, 6.291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.5508e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-2.4016, 4.2318e-05, -2.7338e-07, 7.1387e-10, -1.4059e-12, 0.0),
    10: (-3.7512, 0.00022219, -1.5765e-06, -1.4739e-08, 2.2127e-10, -8.2619e-13),
    11: (-1.8239, 0.00050496, -3.6815e-06, 1.2161e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (42.958, 1.8, 1.7432),  # 1
        (17.378, 5.048, None),
        (23.527, 2.2, 1.53116),
        (13.929, 13.02, None),
        (41.582, 3.0, 1.6727),  # 5
        (141.88, d6, None),
        (23.046, 4.3, 1.7859),
        (84.433, 10.0, None),
        (INF, 6.63, None),
        (-10.117, 1.2, 1.83441),  # 10
        (-14.658, 0.829, None),
        (-22.587, 1.3, 1.7552),
        (63.856, 0.1, None),
        (69.186, 4.4, 1.59522),
        (-29.359, 0.2, None),  # 15
        (325.331, 7.0, 1.497),
        (-16.969, d17, None),
        (31.996, 4.2, 1.62041),
        (312.595, d19, None),
        (INF, 25.75, 1.5168),  # 20
        (INF, 3.35, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10156708B2/example-3")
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
