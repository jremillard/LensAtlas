"""Zoom lens for an instant camera, 87-160 mm, F/8-14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (44.413, 3.481, 124.644),
    2: (24.047, 13.104, 124.647),
    3: (13.504, 22.259, 124.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.0043e-06, -1.2203e-08, 2.3691e-11, -6.6761e-16, -7.7958e-17, 8.4597e-20),
    3: (0.0, -7.4588e-06, -2.4378e-09, -8.4643e-11, 5.8913e-15, 2.3318e-15, -8.5728e-18),
    4: (-1.0, 3.6131e-06, -3.5276e-08, 0.0, -8.9469e-14, -2.2129e-15, 7.6557e-18),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-86.6143, 2.5, 1.48914),  # 1
        (37.9708, d2, None),
        (26.8378, 24.61778, 1.49354),
        (-22.8222, 0.1, None),
        (-27.8741, 2.99731, 1.81265),  # 5
        (-44.0898, d6, None),
        (85.1771, 1.24499, 1.75456),
        (31.8936, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5485313A/table-5")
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
print(json.dumps(out))
