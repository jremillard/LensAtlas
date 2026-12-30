"""Zoom lens, 4 elements, 2.2 to 4.4 mm, f/2.88 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (2.0, 0.5, 0.5, 1.41),
    2: (1.33, 0.58, 1.09, 1.41),
    3: (0.71, 0.87, 1.42, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.8657, 0.0068484, -0.015907, 0.0023924, 0.0006707),
    2: (-0.5431, -0.13782, 0.094883, -0.31155, 0.12776),
    4: (0.2725, -0.017234, -0.026044, 0.0022771, 0.0060925),
    6: (1.1227, 0.0073109, -0.0024448, -0.0008073, 0.010818),
    8: (0.0, 0.068306, -0.062714, 0.19354, -0.1291),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1.80339, 0.6, 1.755),  # 1
        (0.75337, d2, None),
        (INF, 0.2, None),
        (1.82154, 1.2, 1.806),
        (-1.3, 0.5, 1.839),  # 5
        (-2.40189, d6, None),
        (-1.32327, 0.5, 1.839),
        (-3.0371, d8, None),
        (INF, 0.5, 1.517),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068447B2/embodiment-2")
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
