"""Miniature camera lens, 4 elements, 4.67 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.8342, -0.022332, 0.0083721, -0.016592, 0.0, 0.0),
    2: (-9.557, -0.010911, 0.014357, 0.0, 0.0, 0.0),
    3: (-50.0, -0.10136, 0.036593, -0.0059456, 0.0, 0.0),
    4: (-12.642, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (26.976, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.635, -0.034754, 0.02109, -0.0039744, 0.00060216, 0.000192),
    7: (-7.1983, -0.095595, 0.019504, -0.0020038, -6.3429e-05, 3.3331e-05),
    8: (-4.9565, -0.054969, 0.010079, -0.0014012, 0.00010312, -3.2856e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.448, 0.71, 1.6935),  # 1
    (12.6, 0.3, None),
    (-32.118, 0.6, 1.583),
    (2.641, 0.27, None),
    (9.147, 1.08, 1.5318),  # 5
    (-2.862, 0.67, None),
    (2.253, 0.75, 1.583),
    (1.437, 0.6, None),
    (INF, 0.5, 1.51633),
    (INF, 0.603455, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215492B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
