"""Zoom lens, 12 elements, 28.9 to 77.5 mm, f/4 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.1, 9.05, 8.11),
    2: (7.72, 4.43, 26.36),
    3: (10.08, 2.06, 50.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.0610322e-05, 1.730828e-08, 1.781947e-09),
    16: (0.0, 4.0322927e-05, 1.458405e-07, 7.6957961e-10),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (30.0, 0.26, None),
        (32.773, 6.11, 1.6968),
        (-39.175, 0.1, None),
        (185.825, 1.91, 1.6968),  # 5
        (-214.933, d6, None),
        (-24.815, 1.2, 1.83481),
        (10.8, 5.51, 1.80518),
        (171.253, 0.87, None),
        (-88.087, 1.4, 1.49176),  # 10
        (-55.625, 1.32, None),
        (15.256, 6.7, 1.48749),
        (-10.305, 1.5, 1.80518),
        (-32.883, 0.42, None),
        (2240.567, 2.2, 1.73077),  # 15
        (-17.925, d16, None),
        (-47.132, 3.1, 1.80518),
        (-19.003, 1.97, None),
        (-25.034, 1.3, 1.8061),
        (192.956, 4.51, None),  # 20
        (-10.0, 1.4, 1.7725),
        (-27.468, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218476A/example-3")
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
