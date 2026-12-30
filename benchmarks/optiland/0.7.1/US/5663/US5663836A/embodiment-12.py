"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.68. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12
    1: (29.964, 40.0),
    2: (13.528, 53.5),
    3: (3.163, 74.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.0799e-06, 9.5516e-09, -3.933e-12, 0.0),
    2: (-0.372, -8.6532e-06, -8.7852e-09, -1.4244e-10, 0.0),
    6: (0.0, -9.08394e-06, -6.6957e-08, 8.6781e-10, -5.2146e-12),
    11: (-0.1382, -8.5415e-05, -4.2285e-07, -7.2431e-09, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (64.986, 1.8, 1.7859),  # 1
        (13.687, 6.6, None),
        (21.684, 4.1, 1.80518),
        (35.749, d4, None),
        (INF, 1.0, None),  # 5
        (13.249, 9.46, 1.497),
        (-81.062, 1.08, None),
        (-60.268, 1.8, 1.7552),
        (87.061, 2.99, 1.64),
        (-63.052, 1.94, None),  # 10
        (-33.445, 1.8, 1.6935),
        (-94.432, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-12")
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
