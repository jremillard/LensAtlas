"""Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (18.461, 4.326, 8.551, 42.382177),
    2: (5.351, 6.557, 6.816, 46.844812),
    3: (0.3, 7.846, 5.813, 49.422874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.6396e-06, 3.1551e-09, -6.9514e-12, 1.4709e-14),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (43.716, 2.0, 1.86994),  # 1
        (18.989, 14.0, None),
        (-86.359, 1.6, 1.84042),
        (75.253, 18.95, None),
        (95.685, 3.0, 1.69911),  # 5
        (735.641, d6, None),
        (24.693, 1.5, 1.90265),
        (16.576, 4.5, 1.4645),
        (-68.174, 0.1, None),
        (34.47, 2.75, 1.51454),  # 10
        (-139.738, d11, None),
        (-65.912, 2.2, 1.73038),
        (-16.57, 1.5, 1.7481),
        (36.691, d14, None),
        (22.288, 3.0, 1.49782),  # 15
        (81.627, 0.3, None),
        (33.611, 2.0, 1.80458),
        (20.491, 3.6, None),
        (-43.822, 3.5, 1.51454),
        (-20.698, 0.1, None),  # 20
        (77.825, 7.0, 1.49782),
        (-18.604, 1.5, 1.86074),
        (-38.417, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329401A/embodiment-6")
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
