"""Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d29
    1: (0.16, 7.02, 4.11, 0.470436),
    2: (5.37, 1.81, 3.11, 1.471353),
    3: (6.84, 0.34, 4.16, 0.429916),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (22.4174, -0.00623144, -0.000105546, -1.73115e-05),
    19: (0.510561, -0.00344827, 4.58683e-05, -1.23288e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (14.274, 0.3, 1.84666),  # 1
        (7.309, 1.01, 1.603112),
        (-76.524, 0.04, None),
        (6.599, 0.58, 1.696797),
        (17.369, d5, None),  # 5
        (8.182, 0.16, 1.882997),
        (1.559, 0.67, None),
        (-6.012, 0.14, 1.882997),
        (10.283, 0.11, None),
        (3.1, 0.55, 1.84666),  # 10
        (-6.133, 0.05, None),
        (-4.154, 0.14, 1.772499),
        (10.551, d13, None),
        (INF, 0.66, None),
        (-3.512, 0.18, 1.772499),  # 15
        (-15.411, 0.32, None),
        (11.773, 0.81, 1.583126),
        (-3.512, d18, None),
        (5.06, 0.67, 1.583126),
        (-25.181, 0.3, None),  # 20
        (13.185, 0.18, 1.84666),
        (4.105, 0.78, 1.48749),
        (-5.634, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.71, None),  # 25
        (INF, 0.24, 1.55),
        (INF, 3.54, 1.58913),
        (INF, 0.42, 1.52),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6226130B1/example-8")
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
