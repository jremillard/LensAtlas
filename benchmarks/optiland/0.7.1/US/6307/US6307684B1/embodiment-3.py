"""Zoom lens, 8 elements, 28.8 to 72.368 mm, f/4.77 to 10.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (2.58, 7.67, 6.75),
    2: (5.97, 4.22, 17.2),
    3: (10.6, 1.1, 36.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.309, -0.000306283, 8.10602e-06, -1.11498e-06, 5.4238e-08),
    12: (1.461, 0.00023081, 2.2547e-06, -2.6811e-08, 4.9021e-10),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.441, 2.63, 1.72),  # 1
        (36.685, 1.13, None),
        (44.386, 1.0, 1.84666),
        (16.762, d4, None),
        (INF, 0.64, None),  # 5
        (-10.483, 1.42, 1.755),
        (-30.452, 0.17, None),
        (19.991, 2.39, 1.48749),
        (-20.011, 0.37, None),
        (-79.42, 2.86, 1.56384),  # 10
        (-11.208, d11, None),
        (-13.855, 0.3, 1.52288),
        (-15.77, 2.37, 1.71736),
        (-12.424, 1.59, None),
        (-9.79, 1.29, 1.72916),  # 15
        (-142.861, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307684B1/embodiment-3")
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
