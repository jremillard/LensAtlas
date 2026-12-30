"""Zoom lens, 7 elements, 39.9005 to 142.503 mm, f/5.9 to 13.54. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d13
    1: (1.6571, 14.3152, 11.3188),
    2: (10.3996, 5.1803, 42.6444),
    3: (16.9302, 0.8, 68.3712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (6.6803, 0.00040315, 1.0347e-05, -2.4086e-07, 2.5207e-08),
    10: (1.8125, 6.4074e-05, 3.3946e-06, -8.6584e-08, 6.9267e-10),
    11: (-1.1002, -3.8958e-05, 3.6217e-06, -8.4095e-08, 4.8008e-10),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (23.9925, 3.15, 1.497),  # 1
        (-73.4054, 0.8, 1.79504),
        (-276.2215, d3, None),
        (-15.6725, 1.2, 1.83481),
        (75.6936, 3.9, 1.6727),  # 5
        (-108.8275, 1.0, None),
        (INF, 1.0, None),
        (22.092, 2.0, 1.5145),
        (-13.9008, d9, None),
        (-51.4302, 2.05, 1.68893),  # 10
        (-25.8433, 3.8, None),
        (-9.3062, 1.0, 1.755),
        (-46.9466, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-7")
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
