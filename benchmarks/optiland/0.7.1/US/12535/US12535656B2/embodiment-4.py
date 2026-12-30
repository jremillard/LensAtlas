"""Infrared projection lens of three plastic lenses, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-51.445, -0.055663, -1.841, 11.465, -36.06, 57.461, -36.331),
    3: (1.3587, 0.054374, -0.18885, 0.41856, -0.37825, 0.31367, -0.028695),
    4: (-0.87136, 0.022623, -0.22477, 0.76076, -1.5153, 1.543, -0.52939),
    5: (-1.2023, 0.016711, -0.080653, 0.1137, -0.099076, 0.04139, -0.0063165),
    6: (-12.503, 0.037027, -0.01323, 0.00055997, 0.00082735, -0.00018717, 1.1111e-05),
    7: (14.67, -0.042335, 0.035871, -0.017626, 0.0048989, -0.00069824, 3.9674e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.252, None),  # 1
    (-3.22, 0.553, 1.6186),
    (-1.567, 0.604, None),
    (-0.7, 0.941, 1.6186),
    (-1.075, 0.043, None),  # 5
    (4.083, 1.525, 1.6186),
    (-9.406, 2.42, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-4")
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
out["image"] = focus(lens)
print(json.dumps(out))
