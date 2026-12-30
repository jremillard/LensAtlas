"""Wide-angle zoom lens for a reflex camera, 11 elements, 18.5 to 33.99 mm, f/4.2 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d11, d21
    1: (14.5, 7.24, 37.0),
    2: (7.74, 4.31, 44.61),
    3: (1.4, 1.4, 58.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -2.2215e-06, 1.4363e-07, -7.2523e-10),
    6: (-1.0, -4.8036e-05, 4.3888e-08, -9.1037e-10),
}  # fmt: skip


def rows(d8, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (34.174, 1.5, 1.7725),  # 1
        (14.648, 8.49, None),
        (57.681, 1.5, 1.7725),
        (18.098, 4.76, None),
        (64.183, 2.6, 1.52538),  # 5
        (27.812, 1.9, None),
        (83.922, 3.63, 1.80518),
        (-87.099, d8, None),
        (24.334, 4.33, 1.53172),
        (-18.211, 1.6, 1.834),  # 10
        (-131.698, d11, None),
        (INF, 1.7, None),
        (45.117, 2.77, 1.54814),
        (-31.049, 0.15, None),
        (31.703, 3.66, 1.51742),  # 15
        (-18.187, 1.5, 1.79952),
        (177.316, 5.73, None),
        (79.749, 2.0, 1.84666),
        (20.911, 1.42, None),
        (-384.068, 2.64, 1.6968),  # 20
        (-25.001, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853497B2/embodiment-1")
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
