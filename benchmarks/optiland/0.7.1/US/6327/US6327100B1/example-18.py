"""Zoom lens, 8 elements, 38 to 102.499 mm, f/4.671 to 10.835. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d15
    1: (2.0, 0.68973, 7.33769, 7.582),
    2: (6.30857, 0.64113, 3.11753, 27.923),
    3: (8.23895, 0.7, 1.44528, 46.955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.3648e-06, -2.5481e-07, 1.0741e-08, -1.2945e-10),
    9: (0.0, 0.00016387, 2.7074e-06, -4.876e-08, 4.3112e-10),
    10: (0.0, 0.00012054, 3.0604e-06, -3.4777e-08, 2.2971e-10),
    14: (0.0, 9.7476e-06, 7.9913e-08, -7.7106e-09, 9.4422e-11),
}  # fmt: skip


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (10.8785, 2.75, 1.48749),  # 1
        (562.7049, 1.0, 1.79952),
        (25.1515, d3, None),
        (-20.0313, 0.78, 1.48749),
        (158.2946, 1.056, None),  # 5
        (INF, d6, None),
        (11.5132, 3.17, 1.80518),
        (7.0364, 4.65, 1.57135),
        (-21.3857, d9, None),
        (-10.5733, 1.0, 1.788),  # 10
        (-106.065, 0.1, None),
        (-106.758, 3.2, 1.84666),
        (-18.1519, 2.4137, None),
        (-11.3561, 1.0, 1.788),
        (-26.0, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-18")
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
