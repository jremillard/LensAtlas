"""Zoom lens of a digital camera with a field lens, f = 6.48 to 18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (18.1208, 14.4674, -0.0065),
    2: (7.7999, 20.0261, 0.0193),
    3: (3.3243, 26.7805, -0.0038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000525, 5.2921e-06, 6.4048e-07, -1.2484e-08),
    4: (0.0, 8.2291e-05, 2.2189e-05, 0.0, 0.0),
    5: (0.0, 0.001992, -3.2276e-05, 1.5702e-06, -1.7914e-08),
    6: (0.0, 0.001371, -7.1855e-05, 2.7308e-06, -6.9841e-08),
    10: (0.0, -0.004828, 0.000431, -1.8971e-05, 3.5408e-07),
    11: (-1.0, -0.005244, 0.000304, -1.6356e-06, -2.9487e-07),
    12: (0.0, -0.001425, -0.0002, 2.2988e-05, -1.0207e-06),
    13: (0.0, -6.9382e-05, 4.1678e-06, -4.9882e-07, -1.4936e-07),
    14: (0.0, -0.000931, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.413395, 0.9, 1.622861),  # 1
        (5.227829, 2.09504, None),
        (19.014267, 1.797981, 1.590088),
        (-18.648485, 0.806985, None),
        (-6.293434, 0.75, 1.492067),  # 5
        (-21.265424, d6, None),
        (INF, 0.09796, None),
        (6.318702, 2.048937, 1.518721),
        (255.789301, 0.799291, None),
        (-83.171319, 0.736296, 1.590088),  # 10
        (6.161775, 0.39947, None),
        (11.637225, 1.450868, 1.492067),
        (-7.981294, d13, None),
        (26.292159, 3.0, 1.492067),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6373640B1/table-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
