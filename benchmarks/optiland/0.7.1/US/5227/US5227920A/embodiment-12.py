"""Zoom lens, 6 elements, 36 to 68.001 mm, f/4.1 to 7.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (13.209, 10.179752),
    2: (7.749, 24.718649),
    3: (4.0325, 43.411662),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.0, 2.711e-05, 7.873e-07, -9.386e-09, 1.025e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (14.424, 2.0, 1.60342),  # 1
        (29.87, 2.0, None),
        (-13.961, 1.2, 1.79631),
        (17.019, 4.3, 1.5168),
        (-11.539, 1.0, None),  # 5
        (24.938, 2.3, 1.5186),
        (-37.713, d7, None),
        (-28.05, 2.6, 1.81474),
        (-17.613, 3.6, None),
        (-9.898, 1.2, 1.6968),  # 10
        (-57.061, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227920A/embodiment-12")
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
