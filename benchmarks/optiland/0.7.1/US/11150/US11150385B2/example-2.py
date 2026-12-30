"""Telephoto lens, 13 elements, 102.643 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 2.199e-07, -4.073e-11, -2.713e-13, 4.702e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (232.7446, 5.46, 1.59349),  # 1
    (-941.7204, 0.1, None),
    (99.9598, 9.402, 1.49782),
    (-635.5941, 0.1, None),
    (67.8117, 13.106, 1.49782),  # 5
    (-170.8316, 3.5, 1.64769),
    (136.6574, 8.654, None),
    (-132.4272, 4.4, 1.80809),
    (-82.8793, 2.5, 1.48749),
    (43.9005, 16.649, None),  # 10
    (76.6763, 6.7, 1.74397),
    (-145.7505, 0.1, None),
    (365.2993, 1.8, 1.51742),
    (35.1561, 7.5, None),
    (INF, 5.022, None),  # 15
    (-52.4116, 1.8, 1.60482),
    (48.3217, 8.5, 1.76457),
    (-99.2231, 0.1, None),
    (302.9147, 7.0, 1.72916),
    (-46.5754, 1.8, 1.61532),  # 20
    (63.2075, 2.0, None),
    (63.5028, 6.0, 1.90265),
    (-264.5316, 44.624536, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150385B2/example-2")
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
