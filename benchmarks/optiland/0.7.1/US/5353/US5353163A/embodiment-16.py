"""Zoom lens, 7 elements, 24.7 to 47 mm, f/4.1 to 7.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (13.304, 7.022986),
    2: (7.3914, 20.724113),
    3: (3.7713, 36.685136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.758e-05, 1.565e-07, 1.325e-09, 6.892e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.277, 1.4, 1.6968),  # 1
        (8.166, 3.3, None),
        (11.365, 5.6, 1.58144),
        (-25.499, 0.7, None),
        (-13.771, 3.6, 1.79631),  # 5
        (10.503, 3.5, 1.5186),
        (-15.096, 0.2, None),
        (51.118, 2.8, 1.5186),
        (-12.204, d9, None),
        (-29.253, 2.6, 1.7433),  # 10
        (-19.555, 4.8, None),
        (-10.668, 1.3, 1.64),
        (-122.254, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-16")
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
