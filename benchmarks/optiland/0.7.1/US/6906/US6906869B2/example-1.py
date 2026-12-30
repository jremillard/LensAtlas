"""Zoom lens, 8 elements, 28.995 to 106.317 mm, f/5.79 to 13.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.05, 6.660879),
    2: (5.5, 32.443022),
    3: (1.55, 81.874127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.43213e-05, 3.9475e-09, 5.98286e-08, -1.2016e-09),
    8: (0.0, 3.98452e-05, 2.33277e-07, 5.87436e-08, -1.4049e-09),
    10: (23.44, 7.02927e-05, -4.81427e-12, 5.7026e-09, -2.01191e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.646, 1.3, 1.804),  # 1
        (10.11, 4.35, 1.70154),
        (-145.412, 0.2, None),
        (15.725, 1.3, 1.69895),
        (10.286, 3.81, 1.48749),  # 5
        (-144.091, 1.65, None),
        (23.488, 3.54, 1.58313),
        (-22.325, 0.95, None),
        (INF, d9, None),
        (-63.369, 1.77, 1.52542),  # 10
        (-70.086, 0.6, None),
        (-70.086, 2.68, 1.64769),
        (-27.718, 3.8, None),
        (-10.612, 1.52, 1.741),
        (-112.566, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-1")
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
