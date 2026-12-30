"""Zoom lens for a projector, 10 elements, 21 to 17.5 mm, f/2.25 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.87  # no value depends on it

POSITIONS = {  # d4, d8, d12, d22
    1: (6.939, 2.669, 11.07, 7.000686),
    2: (9.267, 5.005, 6.405, 7.00076),
    3: (11.411, 6.464, 2.803, 7.000468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.060506, 5.3927e-06, -5.3237e-08, 4.6953e-11, -4.4854e-13),
}  # fmt: skip


def rows(d4, d8, d12, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.996, 2.5, 1.618),  # 1
        (18.0, 7.639, None),
        (31.04, 2.5, 1.5251),
        (16.454, d4, None),
        (-182.344, 3.65, 1.75),  # 5
        (-48.931, 8.174, None),
        (29.57, 2.954, 1.75),
        (62.412, d8, None),
        (INF, 4.5, None),
        (335.161, 2.5, 1.75),  # 10
        (29.305, 5.045, 1.6935),
        (-50.749, d12, None),
        (-31.93, 2.5, 1.75),
        (50.847, 3.344, None),
        (-162.133, 5.384, 1.618),  # 15
        (-30.112, 0.3, None),
        (608.239, 4.998, 1.618),
        (-56.155, 0.3, None),
        (44.903, 6.034, 1.7545),
        (-184.68, 2.0, None),  # 20
        (INF, 28.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606201B1/embodiment-2")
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
