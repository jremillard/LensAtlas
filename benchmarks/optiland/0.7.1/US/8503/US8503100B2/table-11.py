"""Zoom lens, 11 elements, 4.44 to 65.79 mm, f/3.29 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21
    1: (0.4, 18.246, 4.393, 4.893),
    2: (11.819, 6.155, 2.899, 12.159),
    3: (19.568, 1.331, 23.514, 2.707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.2022, -0.000958566, -4.13376e-05, -6.57337e-07, -2.46907e-07),
    14: (0.0, 1.51758e-05, 1.81944e-06, -2.72186e-06, 7.9642e-08),
    20: (0.0, -0.000177361, -7.79975e-06, 8.58112e-07, -1.18847e-08),
    21: (0.0, -0.0002178, -8.20042e-06, 6.93812e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (32.557, 0.9, 1.90366),  # 1
        (20.658, 3.412, 1.497),
        (197.613, 0.1, None),
        (21.399, 2.803, 1.59282),
        (136.038, d5, None),  # 5
        (81.895, 0.57, 1.883),
        (5.339, 2.887, None),
        (-19.894, 0.57, 1.8042),
        (19.894, 0.347, None),
        (12.06, 1.401, 1.94595),  # 10
        (84.737, d11, None),
        (INF, 0.417, None),
        (6.041, 1.732, 1.58313),
        (-33.182, 0.254, None),
        (6.122, 1.747, 1.48749),  # 15
        (-10.619, 0.42, 1.834),
        (4.908, 0.564, None),
        (46.461, 0.9, 1.48749),
        (-9.678, d19, None),
        (15.156, 1.65, 1.58313),  # 20
        (33.945, d21, None),
        (INF, 0.8, 1.5168),
        (INF, 0.8, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503100B2/table-11")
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
