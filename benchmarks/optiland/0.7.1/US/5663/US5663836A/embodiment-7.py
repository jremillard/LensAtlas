"""Zoom lens, 5 elements, 35 to 70 mm, f/5.4 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10
    1: (25.089, 35.016438),
    2: (12.004, 43.885898),
    3: (2.755, 56.424283),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.2759, -8.538e-06, -9.5837e-09, -1.7605e-10, 0.0),
    6: (-0.5991, 7.3404e-05, 6.0455e-07, 5.2059e-09, 6.5724e-11),
    9: (0.9469, -0.00057999, -4.1946e-06, 8.1235e-08, -3.5585e-09),
    10: (0.4468, -0.00033489, 1.6171e-06, 8.6077e-09, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (464.324, 1.82, 1.834),  # 1
        (19.353, 4.51, None),
        (25.836, 2.89, 1.78472),
        (64.436, d4, None),
        (INF, 1.0, None),  # 5
        (10.29, 7.12, 1.56873),
        (-13.402, 1.5, 1.72342),
        (453.956, 5.26, None),
        (-19.639, 1.8, 1.72916),
        (-75.209, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-7")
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
