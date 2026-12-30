"""Zoom lens for a compact camera, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.4561, 8.4),
    2: (8.2524, 27.08),
    3: (2.3597, 56.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.7917, -5.0613e-05, -2.3409e-07, -1.8797e-09, -3.7562e-12),
    8: (0.0, 4.6253e-05, -1.7117e-07, 3.9666e-09, -8.8487e-12),
    9: (-0.5314, 3.7011e-05, -2.5047e-07, 4.5294e-09, -1.2636e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (27.9305, 2.972, 1.49241),  # 1
        (28.287, 3.86, None),
        (182.7288, 1.492, 1.80518),
        (28.9922, 9.059, 1.58904),
        (-17.1386, 1.02, None),  # 5
        (INF, d6, None),
        (-34.8961, 3.8, 1.51742),
        (-14.0728, 3.314, None),
        (-11.1946, 1.5, 1.62041),
        (603.2023, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
