"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    5: (-0.159018, 0.00459004, 0.0, -4.54418e-06, -1.28609e-08, -6.19631e-10, -4.78023e-12, -2.04508e-14, 1.59913e-16, 5.82337e-18),
    10: (-0.0903393, 0.00427902, 0.0, 6.8418e-07, 2.69934e-08, -4.17368e-10, -7.62582e-12, -1.28071e-12, 0.0, -6.01368e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.806, 8.33, 1.62041),  # 1
    (45.147, 3.23, None),
    (-68.199, 1.67, 1.84666),
    (49.314, 0.81, None),
    (80.124, 2.67, 1.492),  # 5
    (112.653, 0.33, None),
    (61.164, 6.17, 1.69895),
    (-50.144, 21.83, None),
    (-15.946, 2.67, 1.492),
    (-21.943, 46.14, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-25")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
