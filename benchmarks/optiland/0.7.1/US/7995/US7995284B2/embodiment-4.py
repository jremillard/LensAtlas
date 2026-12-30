"""Zoom lens, 11 elements, 5.17 to 15.89 mm, f/3.5 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d15, d18
    1: (0.41, 5.73, 6.19, 2.14),
    2: (3.46, 2.68, 3.87, 4.46),
    3: (5.73, 0.41, 1.66, 6.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00044101, 1.3478e-05, -1.2189e-07, 0.0),
    2: (0.0, -0.00056994, 1.441e-05, -4.2377e-09, 0.0),
    5: (0.0, -0.0002757, -1.5112e-07, -3.8112e-08, -1.1584e-09),
    6: (0.0, -1.4209e-05, 1.8223e-06, -1.2238e-07, 1.1825e-09),
    8: (0.0, -0.00053807, -5.6838e-06, 6.7914e-08, 0.0),
    12: (0.0, -0.00030447, 9.641e-06, -2.2452e-07, 1.2719e-08),
    13: (0.0, -1.0354e-06, 8.1909e-06, -5.4551e-21, 3.2401e-21),
    16: (0.0, -0.00022458, 3.4613e-06, -1.9374e-07, 8.6023e-09),
    23: (0.0, -0.0013449, 3.2639e-05, -2.8825e-06, 8.5555e-08),
}  # fmt: skip


def rows(d6, d11, d15, d18):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (32.0, 0.8, 1.9229),  # 1
        (8.559, 2.1, None),
        (INF, 7.0, 1.9037),
        (INF, 0.25, None),
        (9.775, 2.0, 1.6935),  # 5
        (-16.192, d6, None),
        (-16.089, 0.42, 1.8513),
        (6.786, 0.77, None),
        (-15.184, 0.4, 1.883),
        (9.1, 0.85, 1.9459),  # 10
        (-131.37, d11, None),
        (10.43, 1.32, 1.6226),
        (-19.421, 0.2, None),
        (INF, 1.5, None),
        (INF, d15, None),  # 15
        (13.985, 2.3, 1.6226),
        (-5.644, 0.4, 1.7618),
        (-11.536, d18, None),
        (-17.11, 0.42, 2.0006),
        (24.332, 1.55, None),  # 20
        (8.997, 1.9, 1.4875),
        (-19.026, 3.5, None),
        (-19.402, 0.8, 1.525),
        (-100.0, 1.8, None),
        (INF, 0.5, 1.5567),  # 25
        (INF, 1.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995284B2/embodiment-4")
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
