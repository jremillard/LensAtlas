"""Infrared zoom lens, 4 elements, 35.01 to 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (12.5, 63.036, 51.58, 8.819, 18.0),
    2: (65.536, 10.0, 54.574, 5.8248, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (17.5449, -3.13306e-08, -2.42866e-12, 0.0),
    3: (-100.0013, 6.13608e-07, -1.92476e-09, 1.30313e-12),
    4: (82.4977, 1.26877e-06, -2.48226e-09, 1.49943e-12),
    5: (-2.1716, 1.61863e-07, 6.75443e-10, -9.52129e-13),
    6: (5.2011, -1.52912e-06, 6.19667e-10, -1.65398e-12),
    8: (0.2358, 1.03673e-07, 2.58085e-10, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (217.4855, 9.0, 4.0032),  # 1
        (418.5663, d2, None),
        (-240.7084, 4.5, 4.0032),
        (430.2428, d4, None),
        (67.8117, 7.0, 4.0032),  # 5
        (92.1746, d6, None),
        (37.8153, 5.0, 4.0032),
        (44.8231, d8, None),
        (INF, 1.0, 4.0032),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-2")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
