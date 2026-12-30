"""Zoom lens, 9 elements, 36 to 68 mm, f/4.1 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (4.442, 14.339, 9.546676),
    2: (11.3, 7.726, 22.831396),
    3: (16.859, 2.416, 40.596616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.6754e-05, 3.6325e-07, -2.3252e-09, 9.5961e-11),
    14: (0.0, 2.5407e-05, -9.4908e-08, 4.9774e-09, -3.572e-11),
    17: (0.0, 1.3893e-05, 4.2734e-08, -5.7248e-10, 1.8097e-12),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (31.2168, 1.4, 1.72342),  # 1
        (22.7668, 0.4, None),
        (18.8228, 3.5, 1.497),
        (53.5197, d4, None),
        (-23.9579, 1.0, 1.713),  # 5
        (32.6283, 2.1289, 1.80518),
        (-9717.8768, 1.0, None),
        (INF, 1.0, None),
        (52.3806, 2.4, 1.79952),
        (-19.8623, 1.4198, None),  # 10
        (-12.6935, 1.0, 1.76182),
        (174.4327, 0.7543, None),
        (131.1831, 3.6899, 1.618),
        (-11.5615, d14, None),
        (-34.5181, 3.0689, 1.84666),  # 15
        (-21.9036, 2.7527, None),
        (-17.8345, 1.8, 1.713),
        (169.4993, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5592334A/example-1")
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
