"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.49 to 7.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 10.234, 7.001132),
    2: (7.318, 6.416, 17.71373),
    3: (10.234, 3.5, 32.188615),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.8523e-05, -1.0242e-07, 4.3313e-09, -5.3557e-11),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.7959, 1.4666, 1.80518),  # 1
        (10.9889, 2.5186, 1.48749),
        (18.643, d3, None),
        (INF, 1.8, None),
        (-10.7884, 1.0, 1.58913),  # 5
        (-27.9676, 1.9813, None),
        (139.3309, 2.3392, 1.6398),
        (-20.0662, 0.5012, None),
        (41.5458, 1.0004, 1.80518),
        (15.7488, 3.9982, 1.60729),  # 10
        (-25.8684, d11, None),
        (-22.3919, 2.6169, 1.6398),
        (-15.3974, 0.2, None),
        (-30.5013, 1.4, 1.7725),
        (-448.7953, 4.6, None),  # 15
        (-14.437, 1.7, 1.72916),
        (-42.7598, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-8")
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
