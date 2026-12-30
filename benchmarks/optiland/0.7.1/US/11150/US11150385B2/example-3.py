"""Telephoto lens, 13 elements, 102.618 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 9.463e-07, 3.76e-10, -7.363e-13, 1.038e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (198.2969, 7.671, 1.59349),  # 1
    (-268.6761, 0.1, None),
    (91.7017, 13.288, 1.49782),
    (-128.8392, 3.5, 1.64769),
    (203.5546, 0.1, None),  # 5
    (79.7981, 8.164, 1.49782),
    (1937.332, 7.857, None),
    (-194.7154, 2.5, 1.71999),
    (117.6763, 3.032, None),
    (-1433.3956, 5.2, 1.80809),  # 10
    (-76.3175, 2.5, 1.51742),
    (53.7555, 14.437, None),
    (49.941, 11.096, 1.88462),
    (-83.5165, 1.8, 1.63199),
    (37.7378, 7.5, None),  # 15
    (INF, 7.6, None),
    (-40.8128, 1.8, 1.69044),
    (99.5465, 8.5, 1.72916),
    (-55.0436, 0.1, None),
    (285.1075, 1.8, 1.5539),  # 20
    (41.9042, 8.5, 1.80733),
    (-158.9983, 47.773461, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150385B2/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
