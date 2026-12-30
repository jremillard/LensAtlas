"""Zoom lens, 14 elements, 24.5 to 48.5 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d17, d26
    1: (31.4924, 1.224, 13.3568, 37.9905),
    2: (14.205, 9.3427, 8.8167, 41.1789),
    3: (1.9212, 17.5804, 3.6965, 47.5341),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3627, -3.676e-06, -5.496e-09, 3.604e-12, -1.068e-14),
}  # fmt: skip


def rows(d6, d11, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (213.0216, 1.7, 1.77279),  # 1
        (23.2585, 11.003, None),
        (496.4966, 3.0, 1.6968),
        (249.9164, 0.1, None),
        (41.3034, 4.591, 1.86074),  # 5
        (65.5133, d6, None),
        (71.2235, 1.5, 1.84666),
        (26.5288, 7.545, 1.5168),
        (-195.8696, 0.1, None),
        (44.1757, 5.492, 1.77279),  # 10
        (-237.0751, d11, None),
        (INF, 3.0, None),
        (-40.1526, 1.7, 1.744),
        (131.1518, 1.0, None),
        (42.9285, 4.98, 1.80458),  # 15
        (-70.9154, 1.7, 1.717),
        (41.7347, d17, None),
        (-208.1704, 5.0, 1.744),
        (-33.1322, 0.1, None),
        (101.9474, 4.635, 1.76684),  # 20
        (-178.5845, 2.341, None),
        (-56.7435, 1.5, 1.79504),
        (-78.0953, 0.1, None),
        (104.7901, 8.509, 1.62041),
        (-26.0195, 1.7, 1.86074),  # 25
        (1232.879, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805351A/embodiment-2")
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
