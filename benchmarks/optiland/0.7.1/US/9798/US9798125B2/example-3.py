"""Projection system with a curved mirror, 13 lenses, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.19  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d21, d24, d26, d27
    1: (7.485, 15.115, 114.442, -501.0),
    2: (4.0, 18.271, 114.771, -407.448),
    3: (11.432, 11.5, 114.11, -667.954),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (1.568, -0.00018462, 1.0795e-06, -8.9307e-10, 0.0, 0.0, 0.0),
    12: (-1.3, -0.00014552, 1.2026e-06, -2.8852e-09, 7.1787e-12, 0.0, 0.0),
    18: (-1.0, -4.9287e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-0.88, -2.1276e-05, 2.3023e-08, 3.4187e-11, 0.0, 0.0, 0.0),
    25: (90.0, 5.2778e-06, 3.5342e-10, 6.886e-12, -1.5465e-14, 8.707e-18, 0.0),
    26: (0.0, -1.9738e-05, 2.4506e-08, -3.2514e-11, 3.3868e-14, -2.7739e-17, 9.7163e-21),
    27: (-1.0, 1.6556e-07, -7.4646e-11, 9.9551e-15, -7.2864e-19, -1.4931e-22, 1.8865e-26),
}  # fmt: skip


def rows(d21, d24, d26, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 25.91, 1.51633),  # 1
        (INF, 0.0, None),
        (26.305, 9.6, 1.497),
        (-124.322, 0.2, None),
        (26.243, 7.0, 1.497),  # 5
        (INF, 1.2, 1.84666),
        (64.519, 0.2, None),
        (23.856, 10.5, 1.48749),
        (-18.49, 1.2, 1.90366),
        (89.894, 0.2, None),  # 10
        (41.453, 1.4, 1.73077),
        (27.051, 0.2, None),
        (20.658, 3.0, 1.48749),
        (53.969, 5.782, None),
        (INF, 3.5, None),  # 15
        (38.464, 4.2, 1.84666),
        (-53.454, 3.4, None),
        (1826.548, 1.8, 1.7432),
        (22.758, 17.366, None),
        (62.006, 8.5, 1.62041),  # 20
        (-162.289, d21, None),
        (65.063, 12.5, 1.60342),
        (-66.874, 2.0, 1.84666),
        (117.229, d24, None),
        (-302.516, 2.8, 1.53116),  # 25
        (34.186, d26, None),
        (-55.16, d27, "mirror"),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9798125B2/example-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
