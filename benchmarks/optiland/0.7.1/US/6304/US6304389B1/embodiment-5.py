"""Zoom lens, 9 elements, 1 to 2.837 mm, f/2.59 to 4.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (2.45187, 0.31041, 0.305741),
    2: (1.4419, 0.85279, 0.305689),
    3: (0.36459, 2.49435, 0.305468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.0921138, -0.0107397, 0.00228032, -0.0303751),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (2.9586, 0.1578, 1.804),  # 1
        (1.0963, 0.3337, None),
        (-7.7454, 0.1335, 1.62041),
        (2.0308, 0.0728, None),
        (1.6103, 0.3034, 1.84666),  # 5
        (3.7716, d6, None),
        (INF, 0.1214, None),
        (3.1513, 0.267, 1.804),
        (-6.369, 0.0243, None),
        (1.3178, 0.4733, 1.6393),  # 10
        (-1.9806, 0.4854, 1.7847),
        (1.0076, 0.1092, None),
        (13.6664, 0.2366, 1.48749),
        (-3.6716, 0.54, None),
        (2.0634, 0.2731, 1.8044),  # 15
        (5.0199, d16, None),
        (15.3344, 0.3034, 1.66547),
        (-5.0113, 0.1214, None),
        (INF, 0.4053, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-5")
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
