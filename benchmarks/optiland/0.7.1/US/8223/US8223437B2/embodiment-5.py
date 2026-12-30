"""Zoom lens, 10 elements, 16.5 to 20 mm, f/4 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.83  # no value depends on it

POSITIONS = {  # d7, d10, d18
    1: (14.023, 5.616, 37.170205),
    2: (10.609, 5.884, 39.184839),
    3: (6.809, 6.291, 41.899507),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 3.373e-06, -2.414e-08, -9.047e-10),
    18: (0.0, 1.015e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d10, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (28.402, 1.337, 1.7725),  # 1
        (15.482, 5.544, None),
        (29.12, 1.407, 1.804),
        (14.115, 0.224, 1.52972),
        (10.67, 10.954, None),  # 5
        (24.855, 2.806, 1.84666),
        (38.9, d7, None),
        (30.024, 1.548, 1.76067),
        (15.607, 4.691, 1.56728),
        (-121.552, d10, None),  # 10
        (INF, 1.36, None),
        (29.821, 4.497, 1.497),
        (-19.829, 2.234, 1.8061),
        (-176.56, 5.146, None),
        (62.596, 2.171, 1.84666),  # 15
        (24.664, 0.554, None),
        (42.425, 2.604, 1.58636),
        (-21.71, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223437B2/embodiment-5")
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
