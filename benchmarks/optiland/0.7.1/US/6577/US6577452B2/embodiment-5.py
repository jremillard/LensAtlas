"""Zoom lens, 8 elements, 39.8996 to 123.499 mm, f/5.88 to 12.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (1.3, 13.1511, 11.3138),
    2: (7.5808, 4.9841, 36.6501),
    3: (13.2412, 0.4, 56.7082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.4985, -0.00012547, 1.0894e-06, -7.0719e-08, 1.6096e-09),
    12: (-10.0, 4.9076e-05, -6.0663e-08, -1.6348e-08, 1.6326e-10),
    13: (10.0, -2.2953e-07, 6.7909e-07, -3.1145e-08, 1.9213e-10),
}  # fmt: skip


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (23.0717, 2.8, 1.497),  # 1
        (-35.4061, 0.8, 1.72825),
        (-87.2408, d3, None),
        (-18.624, 0.8, 1.83481),
        (14.3957, 2.4, 1.69895),  # 5
        (-74.4365, 3.25, None),
        (INF, 1.0, None),
        (24.4694, 2.35, 1.497),
        (-8.5451, 0.8, 1.6935),
        (-12.206, 0.1, None),  # 10
        (INF, d11, None),
        (-100.0, 2.35, 1.68893),
        (-30.6295, 4.0, None),
        (-9.3877, 1.0, 1.755),
        (-80.823, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-5")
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
