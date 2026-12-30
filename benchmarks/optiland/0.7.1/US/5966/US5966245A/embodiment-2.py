"""Zoom lens, 12 elements, 8.13 to 80 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (1.5, 55.052, 2.707, 0.1, 3.658422),
    2: (33.071, 23.48, 1.397, 1.416, 3.649934),
    3: (54.549, 2.0, 1.977, 0.844, 3.647469),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.8676e-05, 1.6576e-08, -4.0075e-11),
    21: (0.0, 1.4712e-05, 1.6441e-07, -1.9954e-10),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (88.2065, 1.8, 1.85504),  # 1
        (59.7838, 5.8, 1.57098),
        (-550.259, 0.1, None),
        (56.109, 3.8, 1.4572),
        (155.1498, d5, None),  # 5
        (819.7789, 1.0, 1.62032),
        (22.0124, 6.3499, None),
        (-29.6409, 1.0, 1.69979),
        (29.6976, 0.2, None),
        (29.0354, 2.0, 1.84281),  # 10
        (146.007, d11, None),
        (INF, 1.1, None),
        (33.5424, 6.9327, 1.57098),
        (-14.238, 1.0, 1.76651),
        (-43.0482, d15, None),  # 15
        (31.0185, 5.17, 1.57098),
        (-45.9716, 0.1, None),
        (15.5957, 1.0, 1.88814),
        (10.1763, 4.5724, 1.6052),
        (-18506.0, d20, None),  # 20
        (10.7535, 1.2335, 1.88814),
        (6.3488, 7.3568, None),
        (INF, 5.0, 1.51825),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5966245A/embodiment-2")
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
