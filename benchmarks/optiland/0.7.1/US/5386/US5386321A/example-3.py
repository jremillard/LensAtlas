"""Zoom lens, 5 elements, 39.1 to 58.2 mm, f/5.4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.0045, 10.031652),
    2: (6.1596, 19.333989),
    3: (3.0057, 30.683451),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.0007, 0.0001076, 1.2652e-06, -1.4009e-08, 5.2497e-10),
    9: (-0.2677, -6.6357e-05, 2.2125e-08, -1.5111e-08, 8.1772e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (37.503, 2.07, 1.49216),  # 1
        (39.2314, 3.732, None),
        (938.2603, 1.7, 1.74077),
        (37.9237, 1.157, None),
        (49.3242, 5.0, 1.55232),  # 5
        (-13.2806, 1.0, None),
        (INF, d7, None),
        (-36.0739, 3.299, 1.49216),
        (-33.9627, 7.88, None),
        (-9.7157, 1.64, 1.48749),  # 10
        (-31.4655, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-3")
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
