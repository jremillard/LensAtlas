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

POSITIONS = {  # d6, d13
    1: (17.7824, 14.4697),
    2: (7.2911, 19.9486),
    3: (2.7346, 26.5739),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000886, 1.2326e-05, 1.1968e-06, -4.4145e-08),
    4: (0.0, 0.000724, 2.054e-05, 0.0, 0.0),
    5: (0.0, -2.0255e-05, 3.746e-05, 3.0624e-07, -1.229e-08),
    6: (0.0, -0.000693, 2.2323e-05, 9.3019e-07, -6.3603e-08),
    8: (0.0, 0.000381, 6.6355e-05, -8.865e-07, 5.2665e-07),
    9: (0.0, 0.002213, 0.000183, -1.2291e-05, 9.4402e-07),
    10: (-1.0, 0.006257, -0.000323, -7.683e-07, 3.5456e-07),
    11: (0.0, 0.005164, -0.000357, 5.986e-06, 2.5789e-07),
    14: (0.0, -0.000679, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.718375, 0.9, 1.622861),  # 1
        (5.180316, 2.128085, None),
        (25.02212, 1.698906, 1.590088),
        (-14.881818, 0.745285, None),
        (-8.047344, 0.75, 1.492067),  # 5
        (-90.777547, d6, None),
        (INF, 0.099049, None),
        (7.269058, 1.625025, 1.492067),
        (-13.149202, 1.055737, None),
        (-6.482657, 0.903827, 1.590088),  # 10
        (55.611723, 0.310774, None),
        (338.084521, 2.001306, 1.489142),
        (-6.426239, d13, None),
        (34.305559, 3.0, 1.492067),
        (INF, -0.003250332, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6373640B1/table-9")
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
