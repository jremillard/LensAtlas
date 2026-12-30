"""Zoom lens, 7 elements, 28.381 to 54.878 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (10.7184, 6.765201),
    2: (6.0346, 19.198598),
    3: (3.0198, 34.673216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-100.0, 7.634e-05, -5.937e-07, -7.162e-09, 1.393e-10),
    2: (8.927, 0.0001441, -1.408e-08, -2.213e-08, -1.571e-10),
    11: (-6.38, 4.378e-05, 2.181e-07, 7.409e-10, 2.559e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-375.6894, 1.3814, 1.7424),  # 1
        (20.677, 0.7535, None),
        (41.0394, 2.5116, 1.7552),
        (-20.6383, 0.3139, None),
        (-15.6404, 1.2558, 1.80384),  # 5
        (16.1584, 3.1395, 1.48749),
        (-15.6051, 1.8837, None),
        (99.9455, 3.3907, 1.5186),
        (-10.8218, 1.507, None),
        (INF, d10, None),  # 10
        (-64.1056, 3.3907, 1.7424),
        (-56.8272, 6.6557, None),
        (-9.7163, 1.2558, 1.62041),
        (-38.7667, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-13")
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
