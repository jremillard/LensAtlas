"""Projection zoom lens, 10 elements, 16.5 to 26.42 mm, f/2.2 to 2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.83  # no value depends on it

POSITIONS = {  # d10, d19
    1: (19.74, 33.53),
    2: (2.25, 46.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.52e-05, -9.1337e-08, 6.7392e-11, -1.8826e-12),
    18: (0.0, -4.2356e-05, -1.5996e-07, 1.0255e-09, -1.1181e-11),
    19: (0.0, -3.7755e-06, -1.2353e-07, 9.1034e-10, -8.5339e-12),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (84.2, 5.2, 1.51805),  # 1
        (664.65, 0.2, None),
        (35.87, 2.0, 1.74641),
        (15.28, 5.9, None),
        (42.27, 1.8, 1.51805),  # 5
        (16.46, 11.2, None),
        (-21.37, 1.4, 1.48898),
        (-35.3, 0.5, None),
        (40.21, 2.9, 1.85415),
        (66.0, d10, None),  # 10
        (36.09, 4.2, 1.67305),
        (-408.92, 8.95, None),
        (30.57, 3.6, 1.48898),
        (104.04, 1.8, None),
        (-41.55, 4.3, 1.48898),  # 15
        (-16.56, 1.4, 1.81185),
        (-44.45, 2.3, None),
        (-134.41, 5.0, 1.51805),
        (-18.69, d19, None),
        (INF, 3.0, 1.48898),  # 20
        (INF, 0.48, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7400455B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
out["f1"] = focal_length(build(table[0:10], first=1))
out["f2"] = focal_length(build(table[10:19], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
