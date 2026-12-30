"""Zoom lens, 6 elements, 29 to 50 mm, f/4.5 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.61, 9.7),
    2: (5.81, 22.89),
    3: (3.27, 34.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.0002609953, -1.3475431e-06, 1.581411e-07),
    4: (0.0, -5.1010293e-05, 1.5071552e-06, -5.2968803e-08),
    8: (0.0, 1.4960324e-05, -3.2608025e-07, 6.9066771e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-74.523, 1.3, 1.49186),  # 1
        (81.78, 1.49, None),
        (-16.509, 4.5, 1.49186),
        (-16.696, 0.18, None),
        (29.958, 3.04, 1.51633),  # 5
        (-9.06, 1.3, 1.80518),
        (-12.538, d7, None),
        (-20.254, 2.56, 1.58547),
        (-13.083, 4.06, None),
        (-9.993, 1.4, 1.744),  # 10
        (-54.034, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5162947A/example-5")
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
