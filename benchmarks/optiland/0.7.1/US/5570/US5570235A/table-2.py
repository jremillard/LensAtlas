"""Zoom lens, 7 elements, 36.28 to 77.12 mm, f/4.3 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (8.65, 10.96),
    2: (5.58, 22.26),
    3: (2.72, 44.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.00013809, 1.6803e-06, 1.3881e-09),
    11: (0.0, 2.0111e-05, 7.2824e-07, 0.0),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (17.48, 2.12, 1.58144),  # 1
        (44.845, 1.36, None),
        (-12.413, 1.44, 1.84666),
        (-30.825, 0.88, None),
        (-78.309, 3.43, 1.50137),  # 5
        (-11.94, 0.1, None),
        (54.519, 3.12, 1.56732),
        (-8.963, 1.4, 1.83481),
        (-18.936, d9, None),
        (-55.042, 2.32, 1.58547),  # 10
        (-27.514, 3.89, None),
        (-8.575, 1.4, 1.804),
        (-32.517, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5570235A/table-2")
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
