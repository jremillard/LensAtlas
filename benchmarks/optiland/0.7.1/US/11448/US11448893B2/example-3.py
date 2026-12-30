"""Zoom lens, 19 elements, 14.4 to 27.4 mm, f/2.9 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.72  # no value depends on it

POSITIONS = {  # d11, d18, d19, d24, d33
    1: (35.243, 2.0, 2.445, 17.965, 38.131371),
    2: (24.867, 5.397, 4.222, 13.782, 40.53652),
    3: (1.7, 15.138, 2.415, 1.9, 54.226804),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.9527, 2.13716e-06, 1.80496e-09, 2.3569e-12),
    7: (-1.5149, 6.13782e-06, -1.61401e-09, 0.0),
    33: (-4.0, 1.14512e-05, 1.10533e-08, 0.0),
}  # fmt: skip


def rows(d11, d18, d19, d24, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (57.0, 3.0, 1.804),  # 1
        (33.5, 8.0, None),
        (44.32444, 2.8, 1.74389),
        (20.56616, 14.0, None),
        (116.70614, 1.9, 1.741),  # 5
        (42.67501, 0.2, 1.56093),
        (44.45109, 10.915, None),
        (-78.51969, 2.0, 1.59319),
        (192.14467, 1.855, None),
        (66.4624, 5.433, 1.90265),  # 10
        (-1079.1854, d11, None),
        (98.22853, 1.15, 1.816),
        (30.82561, 4.765, 1.48749),
        (-209.88034, 0.2, None),
        (65.38068, 2.237, 1.7725),  # 15
        (219.70389, 9.164, None),
        (432.6692, 2.537, 1.59349),
        (-77.14457, d18, None),
        (INF, d19, None),
        (-92.08988, 1.15, 1.59349),  # 20
        (-1802.188, 2.5, None),
        (-92.45942, 1.15, 1.6968),
        (89.65294, 2.196, 1.902),
        (1874.5551, d24, None),
        (30.0, 4.0, 1.741),  # 25
        (22.20799, 5.69, 1.49782),
        (150.16612, 0.4, None),
        (31.6609, 1.15, 1.816),
        (19.23435, 8.997, 1.55332),
        (-57.96347, 0.2, None),  # 30
        (-193.93343, 1.15, 1.90265),
        (26.06045, 6.185, 1.59319),
        (-93.12648, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448893B2/example-3")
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
