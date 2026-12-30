"""Wide-angle zoom lens, 14 elements, 20 to 24 mm, f/4.03 to f/4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d21, d27
    1: (9.29, 6.57, 2.22, 52.77),
    2: (6.51, 5.38, 2.94, 56.02),
    3: (4.39, 3.79, 3.7, 58.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.689411, -6.16803e-06, -4.02365e-09, 3.58952e-12, -3.26135e-14),
    27: (0.0, 1.32233e-05, 1.07894e-08, 4.25477e-11, -4.99818e-14),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (54.2893, 3.2, 1.80518),  # 1
        (26.7895, 6.31, None),
        (39.4065, 3.5, 1.58312),
        (16.6215, 9.84, None),
        (98.023, 7.28, 1.65411),  # 5
        (-45.6949, 1.8, 1.497),
        (20.8125, d7, None),
        (248.3695, 2.68, 1.69894),
        (-55.8964, 1.24, None),
        (-26.7992, 1.2, 1.60311),  # 10
        (112.2228, 0.2, None),
        (27.8581, 5.6, 1.56732),
        (-42.2473, d13, None),
        (INF, 8.97, None),
        (-18.0203, 1.0, 1.8348),  # 15
        (-28.9891, 0.2, None),
        (21.0709, 3.23, 1.5927),
        (-77.2625, 0.2, None),
        (71.316, 1.0, 1.834),
        (13.7405, 6.9, 1.497),  # 20
        (-26.1837, d21, None),
        (-16.4391, 1.2, 1.834),
        (-1319.2816, 0.15, None),
        (80.3852, 8.37, 1.497),
        (-21.2473, 0.15, None),  # 25
        (-139.1281, 5.0, 1.58312),
        (-35.0542, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7589905B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
