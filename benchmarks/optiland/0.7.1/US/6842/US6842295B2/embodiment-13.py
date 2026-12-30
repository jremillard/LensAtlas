"""Miniature camera lens, 2 elements, 3.57 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-7.33819, 0.0, -0.00619819, 0.0, -0.0469325, 0.0, -0.0132574, 0.0, 0.0168264),
    2: (-2.33683, 0.0, -0.125998, 0.0, 0.0453613, 0.0, -0.019164, 0.0, 0.0010363),
    3: (-0.005503, -0.044136, -0.00634326, -0.11134, 0.00767245, 0.0474497, -0.025846, 0.0, 0.0),
    4: (-0.35958, -0.000578488, -0.0355185, -0.0540817, 0.00245232, 0.0214214, -0.00775838, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.114, 1.62454, 1.510812),  # 1
    (-4.7336, 0.83316, None),
    (1.8954, 1.20201, 1.588198),
    (1.6914, 1.462, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6842295B2/embodiment-13")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
