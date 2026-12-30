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
    1: (2.1349, 4.3337, 2.5733, 13.6225, 9.416531),
    2: (17.6333, 2.8045, 4.1025, 5.1508, 33.432093),
    3: (24.5778, 1.2553, 5.6517, 1.0735, 62.009177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1755e-06, 2.9219e-08, -8.2462e-10, -2.1634e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (63.1212, 4.27, 1.5186),  # 1
        (-46.8523, 1.381, 1.86074),
        (-76.4097, d3, None),
        (-37.0295, 1.13, 1.79668),
        (24.7002, 0.88, None),  # 5
        (19.3306, 2.888, 1.78472),
        (-122.816, 0.927, None),
        (-22.3702, 1.13, 1.79668),
        (5400.1057, d9, None),
        (-1110.1994, 1.884, 1.5186),  # 10
        (-21.40936, d11, None),
        (INF, 2.512, None),
        (35.9674, 1.884, 1.51823),
        (125.5814, 0.126, None),
        (29.3767, 3.767, 1.5186),  # 15
        (-13.8166, 1.256, 1.80518),
        (-24.3599, 0.377, None),
        (-34.7066, 1.884, 1.80518),
        (-51.3329, d19, None),
        (-55.9076, 3.265, 1.80518),  # 20
        (-17.5684, 0.166, None),
        (-26.1538, 1.256, 1.84042),
        (-83.4784, 4.229, None),
        (-12.376, 1.507, 1.77279),
        (-81.5024, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831768A/embodiment-2")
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
