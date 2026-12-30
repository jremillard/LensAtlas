"""Zoom lens, 13 elements, 38.805 to 146.931 mm, f/3.96 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1349, 4.3709, 2.5361, 16.9404, 9.300422),
    2: (12.8945, 2.6213, 4.2857, 8.9927, 31.446108),
    3: (26.2437, 1.2558, 5.6512, 2.7628, 65.235016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.797e-05, 8.728e-09, -3.8696e-09, 1.8028e-11),
    18: (0.0, 2.3231e-05, -1.4367e-07, 4.9064e-09, -4.0009e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (76.2241, 4.019, 1.5186),  # 1
        (-47.4746, 1.381, 1.86074),
        (-76.6896, d3, None),
        (-53.5482, 1.13, 1.79668),
        (19.168, 0.88, None),  # 5
        (16.8235, 2.763, 1.78472),
        (-509.2328, 1.005, None),
        (-18.6135, 1.13, 1.79668),
        (-86.4849, d9, None),
        (-556.1586, 2.135, 1.5186),  # 10
        (-19.2038, d11, None),
        (INF, 2.26, None),
        (881.8165, 1.256, 1.58518),
        (138.4036, 0.628, None),
        (30.5374, 3.767, 1.48749),  # 15
        (-13.9471, 1.256, 1.86074),
        (-22.5167, 0.628, None),
        (-46.0998, 1.633, 1.49108),
        (-33.9488, d19, None),
        (-81.3711, 3.391, 1.80518),  # 20
        (-22.5435, 0.251, None),
        (-45.3352, 1.256, 1.84042),
        (-152.1781, 4.144, None),
        (-14.9528, 1.507, 1.77279),
        (1174.6127, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831768A/embodiment-4")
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
