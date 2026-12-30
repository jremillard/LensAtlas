"""Zoom lens, 5 elements, 38.9 to 101.9 mm, f/4.61 to 9.99. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d10
    1: (2.47, 16.04, 10.597907),
    2: (2.8, 6.17, 42.093319),
    3: (2.8, 2.35, 74.017078),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.5037e-06, 6.7721e-07, -1.197e-09, 0.0),
    2: (0.0, 0.00013326, 1.3112e-06, 1.2946e-08, 0.0),
    9: (-0.2218, 2.5048e-05, 1.1094e-07, 1.2981e-09, -6.951e-12),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-34.622, 5.0, 1.49241),  # 1
        (-37.255, d2, None),
        (-59.662, 8.01, 1.51633),
        (-9.297, 1.13, 1.84666),
        (-11.556, 1.0, None),  # 5
        (INF, d6, None),
        (-57.108, 3.76, 1.61293),
        (-19.109, 4.16, None),
        (-12.039, 1.8, 1.755),
        (-304.105, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-3")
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
