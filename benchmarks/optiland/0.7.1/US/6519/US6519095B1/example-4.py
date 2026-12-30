"""Zoom lens, 9 elements, 39.153 to 153.049 mm, f/4.76 to 12.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (1.455, 5.415, 7.669, 7.973139),
    2: (6.39, 4.401, 3.749, 25.420953),
    3: (10.054, 3.616, 0.87, 61.891013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.9528e-06, -5.549e-08, 4.433e-10, -4.3855e-12),
    4: (0.0, -7.0283e-05, -1.6612e-06, 3.3048e-07, -9.3189e-09),
    6: (0.0, -9.6189e-07, 1.0425e-06, -3.3554e-07, 9.4266e-09),
    11: (0.0, 6.7767e-05, -1.4835e-06, 2.6595e-08, -1.6932e-10),
    12: (0.0, 0.00022419, -6.6874e-07, 1.2478e-08, 1.4553e-10),
    15: (0.0, 1.8839e-05, -3.9415e-07, 2.6966e-11, 8.1863e-12),
}  # fmt: skip


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.776, 3.1, 1.497),  # 1
        (-25.335, 1.0, 1.7725),
        (-583.005, d3, None),
        (-35.946, 0.83, 1.788),
        (27.785, 0.45, None),  # 5
        (-174.873, 1.28, 1.7552),
        (-20.42, 0.8, None),
        (INF, d8, None),
        (22.995, 0.712, 1.80518),
        (12.202, 3.74, 1.48749),  # 10
        (-11.56, d11, None),
        (-9.727, 0.8, 1.788),
        (125.767, 0.55, None),
        (1400.966, 3.65, 1.84666),
        (-18.097, 1.941, None),  # 15
        (-12.986, 0.8, 1.7432),
        (-51.694, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-4")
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
