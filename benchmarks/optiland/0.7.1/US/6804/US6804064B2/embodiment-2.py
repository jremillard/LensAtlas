"""Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.78 to 4.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (21.111, 1.926, 3.29, 1.044933),
    2: (8.942, 6.892, 3.1, 0.9479885),
    3: (1.606, 14.611, 3.1, 0.9409056),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (0.0, -0.000210448, 5.04148e-06, -2.42816e-08, -6.56401e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.0005491, -1.35386e-06, 4.53082e-07, -2.60541e-08, 5.8768e-10, -1.13968e-12, -1.92632e-13, 2.36265e-15),
    8: (0.0, -8.89606e-05, -1.65729e-06, -4.6209079e-08, 2.47332e-09, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.000487327, -1.41052e-05, 5.40166e-07, 3.75653e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000161674, -8.59375e-06, -7.3302e-07, 2.44131e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -7.85817e-05, 1.08028e-06, -6.5502e-08, 1.31296e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (14.775, 1.21, 1.8042),  # 1
        (7.448, 3.77, None),
        (56.813, 1.41, 1.53048),
        (8.551, 3.06, None),
        (17.779, 1.88, 1.84666),  # 5
        (50.274, d6, None),
        (INF, 1.0, None),
        (7.718, 1.75, 1.7433),
        (18.026, 1.0, None),
        (13.857, 3.39, 1.80518),  # 10
        (4.65, 3.76, 1.48749),
        (24.198, 0.5, None),
        (14.578, 3.0, 1.53048),
        (122.346, d14, None),
        (10.918, 1.58, 1.53048),  # 15
        (16.371, d16, None),
        (INF, 3.33, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6804064B2/embodiment-2")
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
