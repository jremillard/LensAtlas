"""Zoom lens, 12 elements, 8 to 38 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19, d23
    1: (0.65, 22.08, 6.51, 3.34, 0.8075251),
    2: (8.33, 10.84, 13.1, 1.69, 0.8033309),
    3: (12.5, 2.1, 21.26, 1.5, 0.8082101),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.0, -4.6858e-05, 7.3529e-07, -2.2676e-08),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (28.136, 1.0, 1.84666),  # 1
        (17.647, 3.67, 1.7725),
        (360.525, d3, None),
        (64.697, 0.9, 1.883),
        (7.593, 3.31, None),  # 5
        (-17.513, 0.8, 1.7725),
        (92.664, 0.1, None),
        (19.259, 2.34, 1.84666),
        (-57.895, d9, None),
        (INF, 0.9, None),  # 10
        (10.82, 3.27, 1.58913),
        (-31.253, 0.1, None),
        (13.549, 2.62, 1.48749),
        (-14.536, 1.5, 1.80518),
        (-46.516, 0.1, None),  # 15
        (11.836, 1.5, 1.801),
        (5.581, d17, None),
        (23.903, 2.0, 1.58913),
        (INF, d19, None),
        (INF, 1.51, 1.51633),  # 20
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6975461B2/embodiment-3")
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
