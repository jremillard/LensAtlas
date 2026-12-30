"""Zoom lens, 9 elements, 35 to 70 mm, f/4.06 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d18
    1: (2.413, 8.872, 6.381868),
    2: (6.323, 4.961, 17.63659),
    3: (9.146, 2.139, 32.48002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 7.7404e-05, -1.4976e-06, 4.6999e-08, -5.8373e-10),
}  # fmt: skip


def rows(d3, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (12.1053, 0.95, 1.76182),  # 1
        (8.6794, 3.1673, 1.62374),
        (15.4079, d3, None),
        (INF, 1.2803, None),
        (-12.1406, 0.7107, 1.58904),  # 5
        (-50.4567, 0.1, None),
        (12.7936, 2.3159, 1.6727),
        (12.1983, 0.4071, None),
        (27.9667, 2.0993, 1.51633),
        (-19.5626, 1.8038, None),  # 10
        (33.3262, 2.3263, 1.56384),
        (-35.3802, d12, None),
        (-13.5443, 1.5848, 1.84666),
        (-12.5442, 0.1163, None),
        (-21.0657, 1.38, 1.7725),  # 15
        (-111.9229, 2.9383, None),
        (-18.0059, 1.58, 1.713),
        (-45.6037, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148321A/embodiment-3")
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
