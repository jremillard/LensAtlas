"""Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.17, 4.0, 1.11, 0.7, 0.2540144),
    2: (3.06, 1.11, 0.6, 1.21, 0.2671262),
    3: (3.61, 0.56, 1.11, 0.7, 0.2778962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.74811, 0.0827221, -0.0126201, -0.00276345, 0.00955652, 0.0),
    13: (-2934.87, 0.0291161, -0.00149451, -0.00275977, 0.0162846, 0.0),
    16: (-13.7806, 0.144168, -0.0392382, -0.211157, 0.379033, -0.197113),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (11.58, 0.37, 1.84666),  # 1
        (5.42, 1.95, 1.696797),
        (-57.296, 0.05, None),
        (4.421, 0.95, 1.696797),
        (10.702, d5, None),  # 5
        (9.879, 0.19, 1.882997),
        (1.265, 0.65, None),
        (-1.638, 0.19, 1.757028),
        (1.51, 0.73, 1.84666),
        (-4.811, d10, None),  # 10
        (INF, 0.35, None),
        (1.53, 0.93, 1.583126),
        (-295.028, 0.05, None),
        (2.002, 0.21, 1.84666),
        (1.283, d15, None),  # 15
        (2.135, 0.93, 1.583126),
        (-1.587, 0.19, 1.84666),
        (-3.839, d18, None),
        (INF, 0.62, 1.5168),
        (INF, 0.29, 1.55232),  # 20
        (INF, 0.19, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751029B2/example-3")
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
