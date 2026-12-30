"""Zoom lens, 8 elements, 39.77 to 141.12 mm, f/5.46 to 15.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (8.8791, 7.486),
    2: (3.6798, 31.562),
    3: (0.95, 76.414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 0.0001853, -1.0575e-06, 3.202e-08, 2.4877e-09),
    11: (0.0, 0.00073347, -1.4938e-05, 2.0899e-07, -8.8459e-10),
    13: (-14.7077, -0.00074976, 6.826e-06, 6.461e-08, -1.6455e-09),
    14: (0.0, -0.00031363, -4.6138e-07, 6.5908e-08, -6.1406e-10),
    15: (0.0, -5.8257e-06, 3.5184e-07, 8.3828e-09, 9.1122e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-11.2949, 0.6, 1.788),  # 1
        (-18.7763, 0.2, None),
        (13.5863, 2.7, 1.497),
        (-11.2611, 0.1732, None),
        (-10.8412, 0.77, 1.603),  # 5
        (-16.4838, 2.3981, None),
        (INF, 0.6, None),
        (35.3535, 0.777, 1.741),
        (8.669, 3.2831, 1.53996),
        (-96.2277, d10, None),  # 10
        (-19.0022, 1.0709, 1.7859),
        (-148.4968, 0.9054, None),
        (35.9954, 3.997, 1.84666),
        (-70.5993, 3.6547, None),
        (-9.5288, 1.2, 1.7725),  # 15
        (-32.0035, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396643B1/example-7")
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
