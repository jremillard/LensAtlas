"""Optical disc objective with movable collimator, 3 elements, NA 0.606. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 4
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d6, d7
    1: (5.51, 2.277, 0.5),
    2: (4.54, 2.271, 0.6),
    3: (3.78, 2.258, 0.7),
    4: (1.35, 2.14, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (-0.759018, 0.00131123, 2.39974e-05, -6.00326e-07, 1.49845e-09, 1.19194e-09, -8.33804e-10, -3.6357e-10, -9.18546e-11),
    6: (-28.9545, 0.000504544, 1.34683e-06, -1.10963e-05, -2.16471e-06, -2.39574e-07, 4.79899e-09, 9.88653e-09, -5.23731e-10),
}  # fmt: skip


def rows(d2, d6, d7):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-16.307, 1.5, 1.82793),  # 1
        (26.298, d2, None),
        (106.757, 2.0, 1.82793),
        (-17.203, 2.0, None),
        (2.75, 3.4, 1.49936),  # 5
        (-7.228, d6, None),
        (INF, d7, 1.57747),
        (INF, 0.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5818643A/embodiment-11")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
