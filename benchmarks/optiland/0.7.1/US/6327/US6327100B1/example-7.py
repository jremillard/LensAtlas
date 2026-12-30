"""Zoom lens, 10 elements, 39 to 150.3 mm, f/4.64 to 13.36. Optiland 0.7.1.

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

POSITIONS = {  # d3, d13, d18
    1: (2.0, 7.21914, 7.12),
    2: (7.23869, 3.71482, 25.2),
    3: (9.98634, 1.61866, 61.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.1427e-05, 1.2721e-07, 1.1644e-09, 1.5896e-11),
    4: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -1.7064e-05, 1.6356e-06, -1.1806e-07, 2.9691e-09),
    13: (0.0, 0.00013428, -2.2088e-06, 6.0879e-08, -9.2974e-10),
    14: (0.0, 0.0002288, -4.5921e-07, -2.538e-09, 1.4377e-10),
    17: (0.0, -6.9845e-06, 4.7047e-07, 4.2878e-11, 1.4785e-11),
}  # fmt: skip


def rows(d3, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (12.5724, 2.95, 1.48749),  # 1
        (-34.2394, 0.8, 1.804),
        (68.0812, d3, None),
        (-25.0518, 0.9, 1.72916),
        (217.4258, 1.0371, None),  # 5
        (INF, 0.7778, None),
        (20.6537, 2.45, 1.6668),
        (-11.0629, 0.7, 1.801),
        (-32.9641, 1.0245, None),
        (INF, 0.7, None),  # 10
        (23.8718, 1.05, 1.80518),
        (10.0663, 4.341, 1.48749),
        (-19.1265, d13, None),
        (-9.3791, 1.1, 1.7725),
        (-59.0525, 5.0, 1.84666),  # 15
        (-15.423, 0.7777, None),
        (-12.7768, 1.35, 1.788),
        (-129.4511, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-7")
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
