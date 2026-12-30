"""Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d21, d27
    1: (1.3, 14.735, 4.8, 33.13947),
    2: (19.406, 7.506, 1.9, 50.92668),
    3: (33.552, 1.2, 0.7, 63.6877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -7.1639468e-07, 5.2909389e-08, -1.5444212e-09, 1.4666388e-11, -5.0346363e-14),
    24: (0.0, -1.2662318e-05, -1.8371721e-06, 6.4823035e-08, -1.6739676e-09, 1.5325296e-11),
    25: (0.0, 8.0098384e-05, -1.4551791e-06, 5.4084513e-08, -1.2612528e-09, 1.0743852e-11),
}  # fmt: skip


def rows(d6, d14, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (80.507, 1.5, 1.8335),  # 1
        (50.638, 0.01, 1.514),
        (50.638, 6.3, 1.60311),
        (-590.399, 0.1, None),
        (36.741, 4.33, 1.4931),  # 5
        (91.218, d6, None),
        (91.218, 1.3, 1.76743),
        (11.256, 4.44, None),
        (-33.551, 1.0, 1.7545),
        (45.126, 0.1, None),  # 10
        (22.081, 2.78, 1.8335),
        (-81.335, 1.29, None),
        (-26.837, 1.0, 1.7545),
        (267.9, d14, None),
        (INF, 0.72, None),  # 15
        (19.552, 3.7, 1.51823),
        (-70.651, 0.1, None),
        (20.75, 4.0, 1.48749),
        (-30.525, 1.35, None),
        (-19.354, 1.0, 1.84666),  # 20
        (266.334, d21, None),
        (25.488, 4.24, 1.51742),
        (-18.13, 1.6, None),
        (-31.725, 1.4, 1.76743),
        (29.2, 1.25, None),  # 25
        (30.049, 2.15, 1.67339),
        (220.193, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081385A/comparable-example")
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
