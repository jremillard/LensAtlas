"""Zoom lens, 8 elements, 3.333 to 9.0614 mm, f/2.8 to 5.1198. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d8, d14, d20
    1: (1.13294, 8.76455, 1.29551, 0.5),
    2: (3.42982, 3.08141, 4.68177, 0.5),
    3: (1.57338, 0.85, 8.76961, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0015287, -1.2472e-05, 5.4883e-07),
    4: (0.0, -0.00081458, 2.3177e-05, 1.6322e-06),
    5: (0.0, -0.00047517, 2.2207e-05, 1.8789e-06),
    6: (0.0, 0.00031788, -1.0775e-05, -5.5304e-08),
    8: (0.0, 0.00018445, -1.5848e-05, 1.3933e-06),
    10: (0.0, -0.00046799, -7.1673e-06, 4.9509e-06),
    11: (0.0, 0.0016257, 7.1053e-06, -8.9714e-06),
    12: (0.0, -0.00060984, 6.3349e-05, -2.5095e-05),
    14: (0.0, -0.00040945, 0.00023153, -1.8233e-05),
    15: (0.0, -0.0018969, 0.00046283, 2.0204e-06),
    16: (0.0, 0.010353, -0.00020638, 7.729e-05),
}  # fmt: skip


def rows(d5, d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-6.28, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, 0.47, None),
        (38.81, 1.2, 1.762),
        (-20.94, d5, None),  # 5
        (-7.08, 0.85, 1.4875),
        (12.24, 1.18, 1.7552),
        (169.86, d8, None),
        (INF, 0.1, None),
        (5.05, 1.68, 1.6204),  # 10
        (-8.69, 0.1, None),
        (34.0, 1.3, 1.744),
        (-6.12, 2.9, 1.7215),
        (3.67, d14, None),
        (-73.57, 3.91, 1.4875),  # 15
        (-3.2, 0.11, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-11")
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
