"""Vari-focal lens, 7 elements, 7 to 21 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d7, d10, d13
    1: (33.251, 0.6, 1.6, 19.36928),
    2: (16.473, 12.04, 6.938, 19.36931),
    3: (4.518, 12.967, 17.965, 19.37036),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 2.2391e-05, 5.5529e-07),
}  # fmt: skip


def rows(d5, d7, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (15.8324, 1.0, 1.7725),  # 1
        (9.3824, 3.4, None),
        (28.8811, 3.6, 1.80518),
        (-71.9406, 1.0, 1.7725),
        (12.5437, d5, None),  # 5
        (39.1309, 2.8, 1.60311),
        (-59.5657, d7, None),
        (39.8143, 1.0, 1.80518),
        (13.3682, 5.8, 1.6968),
        (-21.548, d10, None),  # 10
        (-6.1515, 1.6, 1.49216),
        (-6.7778, 1.0, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5157550A/embodiment-27")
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
