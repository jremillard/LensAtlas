"""Zoom lens for reflex cameras, 18 elements, 29.07 to 193 mm, f/3.69 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d23, d33
    1: (1.768, 19.553, 5.785, 41.12442),
    2: (23.261, 10.101, 3.36, 62.04248),
    3: (42.131, 0.969, 1.913, 73.85027),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.8366, 9.76517e-06, 8.27233e-09, 1.82191e-11, 6.33815e-13),
    17: (-0.1979, 3.72528e-06, 3.39383e-08, 1.6258e-11, -1.73954e-12),
    30: (1.3716, 6.11041e-07, 1.08319e-07, 2.76656e-10, 1.51768e-11),
}  # fmt: skip


def rows(d6, d15, d23, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (179.53, 1.5, 1.84666),  # 1
        (61.3, 1.0, None),
        (61.62, 6.5, 1.6968),
        (-426.53, 0.2, None),
        (48.45, 3.8, 1.7725),  # 5
        (99.01, d6, None),
        (67.95, 0.2, 1.5361),
        (55.55, 0.8, 1.83481),
        (14.26, 5.8, None),
        (-35.32, 0.9, 1.72),  # 10
        (58.73, 0.1, None),
        (30.04, 3.8, 1.84666),
        (-36.56, 0.7, None),
        (-23.34, 0.8, 1.83481),
        (-643.51, d15, None),  # 15
        (INF, 0.9, None),
        (34.75, 0.2, 1.5361),
        (34.75, 2.6, 1.79952),
        (-2289.84, 0.1, None),
        (26.02, 2.5, 1.72),  # 20
        (157.33, 1.4, None),
        (-38.27, 0.8, 1.84666),
        (173.64, d23, None),
        (23.69, 4.3, 1.51633),
        (-59.67, 0.2, None),  # 25
        (58.16, 0.8, 1.8061),
        (17.46, 0.7, None),
        (24.79, 3.8, 1.51823),
        (-36.01, 0.2, 1.5361),
        (-36.01, 0.2, None),  # 30
        (152.16, 5.8, 1.53172),
        (-10.2, 0.8, 1.7725),
        (513.23, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6437923B1/embodiment-1")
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
