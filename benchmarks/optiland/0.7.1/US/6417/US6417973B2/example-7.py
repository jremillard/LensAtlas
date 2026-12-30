"""Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.684 to 4.489. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (12.81554, 2.4746, 0.88665, 1.206199),
    2: (4.21755, 6.9624, 1.49525, 1.207209),
    3: (1.5, 12.52366, 1.37807, 1.207112),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00036659, -4.1952e-05, -1.6473e-07),
    13: (0.0, -0.0004839, -1.3717e-07, 8.2327e-06),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (23.0267, 2.3, 1.834),  # 1
        (61.6747, 0.4, None),
        (15.9771, 0.7, 1.8061),
        (5.5, 3.2, None),
        (-71.2824, 0.7, 1.7725),  # 5
        (10.6103, 0.5, None),
        (8.4732, 1.9, 1.84666),
        (19.1024, d8, None),
        (INF, 1.2, None),
        (4.2893, 2.5, 1.8061),  # 10
        (INF, 0.7, 1.7847),
        (3.2649, 0.8, None),
        (6.1863, 1.8, 1.6935),
        (-176.5384, d14, None),
        (15.9331, 2.0, 1.48749),  # 15
        (-27.9214, d16, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
