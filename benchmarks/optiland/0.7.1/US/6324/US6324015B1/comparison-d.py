"""Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.134e-07, 4.6e-11, 4.115e-14, 1.009e-18),
    4: (2.496, 2.3e-07, -2.217e-11, -1.919e-14, -7.905e-18),
    6: (-2.149, 2.136e-08, 3.543e-13, -8.137e-17, 6.073e-20),
    7: (0.0, 2.204e-08, 1.48e-12, -3.712e-16, 1.285e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (402.071, 5.9, 2.403),  # 1
    (-942.046, 8.7, None),
    (-104.444, 9.2, 2.403),
    (-170.218, 53.8, None),
    (2113.454, 15.8, 4.003),  # 5
    (-229.588, 1.0, None),
    (-499.455, 4.3, 2.403),
    (855.181, 92.083, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6324015B1/comparison-d")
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
