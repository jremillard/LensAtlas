"""Zoom lens, 16 elements, 1 to 21.057 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d23, d28, d30
    1: (0.184, 9.457, 1.686, 0.586, 0.566692),
    2: (7.703, 1.938, 0.7, 1.572, 0.56673),
    3: (9.029, 0.612, 2.017, 0.255, 0.568395),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.160601, -0.0021893, -9.85084e-05, 1.45786e-05, -2.15771e-06),
    24: (-0.658853, -0.000457647, -1.05701e-05, 6.2499e-06, -5.87955e-07),
}  # fmt: skip


def rows(d7, d14, d23, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (26.2087, 0.49, 1.84666),  # 1
        (14.7706, 1.469, 1.497),
        (-114.526, 0.049, None),
        (12.5245, 0.876, 1.497),
        (54.2087, 0.049, None),  # 5
        (8.8958, 0.837, 1.497),
        (20.8989, d7, None),
        (18.3065, 0.171, 1.755),
        (1.9052, 0.938, None),
        (-11.0709, 0.147, 1.883),  # 10
        (8.8367, 0.049, None),
        (3.2037, 1.178, 1.7552),
        (-3.1296, 0.147, 1.883),
        (10.0915, d14, None),
        (INF, 1.263, None),  # 15
        (-4.2208, 0.147, 1.7552),
        (7.7645, 0.495, 1.92286),
        (-9.9555, 0.147, None),
        (12.1878, 1.202, 1.58913),
        (-2.6827, 0.208, 1.801),  # 20
        (-11.7616, 0.073, None),
        (143.7374, 1.155, 1.497),
        (-4.093, d23, None),
        (6.385, 1.224, 1.6935),
        (82.9604, 0.122, None),  # 25
        (6.0637, 0.147, 1.84666),
        (3.3544, 1.102, 1.48749),
        (48.9615, d28, None),
        (INF, 3.807, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738185B2/embodiment-2")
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
