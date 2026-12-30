"""Zoom lens, 8 elements, 85.75 to 80.13 mm, f/2.9 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.06, 11.73, 3.24, 39.012353),
    2: (11.06, 1.0, 5.26, 47.727558),
    3: (0.69, 14.9, 3.24, 38.997404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.7132e-06, 9.1467e-10, 9.6849e-12),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (56.939, 5.29, 1.618),  # 1
        (-721.111, 0.07, None),
        (50.771, 3.46, 1.58913),
        (96.679, 5.27, None),
        (-206.108, 1.4, 1.7847),  # 5
        (110.691, d6, None),
        (INF, 2.89, None),
        (-39.98, 1.03, 1.57099),
        (38.648, 3.17, None),
        (-132.881, 2.4, 1.7725),  # 10
        (-47.202, 0.07, None),
        (46.518, 6.21, 1.5924),
        (-49.221, d13, None),
        (-79.215, 4.49, 1.7725),
        (-31.23, d15, None),  # 15
        (-26.427, 1.17, 1.66672),
        (-372.198, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-20")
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
