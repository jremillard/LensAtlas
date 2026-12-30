"""Zoom lens, 12 elements, 6.942 to 19.616 mm, f/3.72 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d20, d27
    1: (0.80028, 6.16453, 4.46935, 5.74098, 1.35703, 0.599845),
    2: (6.50053, 1.00015, 3.93342, 3.17603, 3.92203, 0.600014),
    3: (10.23411, 1.00015, 0.19991, 1.39988, 5.69817, 0.599929),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.7459e-05, -5.565e-07, 1.1231e-08),
    6: (0.0, -6.7799e-05, -1.3399e-07, 6.5987e-09),
    13: (0.0, -0.00024541, -7.6539e-06, -4.0105e-08),
    14: (0.0, 0.00018427, -7.3705e-06, 0.0),
    18: (0.0747, -7.1817e-05, -8.6364e-06, 2.7686e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (18.8005, 0.8, 2.00069),  # 1
        (8.5395, 1.8, None),
        (INF, 7.4, 2.00069),
        (INF, 0.2, None),
        (15.5119, 2.2, 1.76802),  # 5
        (-24.4048, d6, None),
        (-19.9886, 0.6, 1.755),
        (8.9315, 0.71, None),
        (-61.5185, 0.6, 1.755),
        (6.786, 1.35, 2.00069),  # 10
        (29.7103, d11, None),
        (INF, d12, None),
        (8.1504, 2.5, 1.58313),
        (-12.5408, 0.2, None),
        (8.7465, 2.5, 1.568829),  # 15
        (-12.9663, 0.6, 1.90366),
        (8.5922, d17, None),
        (10.5314, 2.7, 1.59201),
        (-6.9443, 0.6, 2.00069),
        (-11.7412, d20, None),  # 20
        (-7.9335, 0.6, 2.00069),
        (8.0501, 2.3, 1.94595),
        (-19.7209, 0.5528, None),
        (INF, 0.65, 1.54437),
        (INF, 1.5, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040613B2/example-3")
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
