"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d8, d10
    1: (5.5, 16.407, 4.685, 7.472203),
    2: (5.447, 8.104, 4.861, 30.484788),
    3: (5.24, 2.998, 5.0, 69.025529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.1554e-05, -2.387e-07, -2.1047e-09, 5.2734e-12),
    3: (0.0, -8.2534e-06, -1.7056e-07, 6.3689e-10, -1.1925e-11),
    7: (0.0, 5.7554e-06, 1.8904e-07, 2.8612e-09, -3.9082e-11),
    9: (0.0, 1.186e-06, -4.7085e-08, -3.0473e-09, 2.6984e-11),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (30.79, 2.0, 1.72916),  # 1
        (21.539, d2, None),
        (83.346, 4.0, 1.80518),
        (31.29, 5.7, 1.56873),
        (-14.325, 1.0, None),  # 5
        (INF, d6, None),
        (-25.798, 3.0, 1.58423),
        (-17.169, d8, None),
        (-12.318, 1.8, 1.72916),
        (-98.478, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-10")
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
