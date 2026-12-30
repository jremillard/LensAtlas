"""Zoom lens, 13 elements, 39.0114 to 166.6532 mm, f/3.79 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1462, 5.1074, 3.0988, 18.1796, 9.8446),
    2: (12.2941, 2.8677, 5.3385, 10.0287, 32.4166),
    3: (26.1956, 1.2625, 6.9437, 1.8874, 77.1679),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.8615e-05, -1.2863e-07, 1.4575e-09, -2.2706e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (69.1333, 4.04, 1.48749),  # 1
        (-39.831, 1.389, 1.86074),
        (-61.6027, d3, None),
        (-45.5295, 1.136, 1.79668),
        (18.1545, 0.884, None),  # 5
        (17.2091, 3.156, 1.78472),
        (-113.373, 1.01, None),
        (-21.4719, 1.136, 1.79668),
        (-315.9563, d9, None),
        (-544.2116, 2.146, 1.5168),  # 10
        (-20.4659, d11, None),
        (INF, 2.273, None),
        (-42.4553, 1.263, 1.58518),
        (-63.0506, 0.379, None),
        (30.7696, 3.409, 1.48749),  # 15
        (-13.7697, 1.263, 1.86074),
        (-22.0259, 2.02, None),
        (-25.25, 1.641, 1.49108),
        (-21.0319, d19, None),
        (-78.4639, 3.156, 1.80458),  # 20
        (-23.8209, 0.253, None),
        (-58.1796, 1.263, 1.79668),
        (-233.135, 4.293, None),
        (-15.9354, 1.515, 1.77279),
        (504.2188, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5828499A/embodiment-3")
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
