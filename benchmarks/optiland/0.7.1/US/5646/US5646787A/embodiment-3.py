"""Zoom lens, 6 elements, 39.3 to 101.3 mm, f/4.66 to 9.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (15.8037, 7.802038),
    2: (7.7314, 29.886924),
    3: (2.7, 65.396298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.9793, -7.7289e-05, -5.175e-07, -1.8953e-09, 6.062e-11, -9.2184e-13),
    7: (2.359, 6.1437e-05, 4.2736e-07, -3.8212e-09, 9.7732e-11, -5.7392e-13),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (27.216, 2.0, 1.49271),  # 1
        (26.6873, 3.723, None),
        (591.4598, 1.5, 1.80518),
        (30.0723, 8.542, 1.61484),
        (-16.2005, 1.0, None),  # 5
        (INF, d6, None),
        (-39.2669, 0.1, 1.5254),
        (-90.5659, 3.2, 1.58144),
        (-24.1773, 4.635, None),
        (-11.0715, 1.5, 1.72916),  # 10
        (-41.6818, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646787A/embodiment-3")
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
