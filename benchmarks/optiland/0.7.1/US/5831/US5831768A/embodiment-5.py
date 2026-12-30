"""Zoom lens, 13 elements, 38.794 to 153.2222 mm, f/3.9 to 10. Optiland 0.7.1.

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
    1: (2.1349, 4.4061, 3.1288, 16.8012, 9.0593),
    2: (12.551, 2.4325, 5.1024, 8.94, 30.721),
    3: (24.9955, 1.2558, 6.2791, 1.8774, 70.1322),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.1495e-05, -4.1308e-08, -1.68e-09, 1.0232e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (73.3723, 4.019, 1.48749),  # 1
        (-41.3728, 1.381, 1.86074),
        (-63.506, d3, None),
        (-40.8258, 1.13, 1.79668),
        (21.8873, 0.88, None),  # 5
        (18.8014, 3.14, 1.78472),
        (-125.2349, 1.005, None),
        (-20.9542, 1.13, 1.79668),
        (-221.6574, d9, None),
        (437.8482, 2.135, 1.5168),  # 10
        (-20.1039, d11, None),
        (INF, 2.26, None),
        (-44.4771, 1.256, 1.58518),
        (-62.7167, 0.377, None),
        (28.0309, 3.391, 1.48749),  # 15
        (-14.9351, 1.256, 1.86074),
        (-24.7823, 2.009, None),
        (-24.3656, 1.633, 1.49108),
        (-20.8522, d19, None),
        (-62.9139, 3.14, 1.80518),  # 20
        (-22.4198, 0.251, None),
        (-53.4113, 1.256, 1.79668),
        (-214.28, 4.27, None),
        (-15.0687, 1.507, 1.77279),
        (-827.983, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831768A/embodiment-5")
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
