"""Zoom lens, 7 elements, 29 to 78 mm, f/4 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (11.64, 8.3),
    2: (5.39, 29.43),
    3: (2.3, 57.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 5.761e-05, -7.034e-08, 1.382e-09),
    10: (0.0, 6.213e-05, -6.701e-08, 6.169e-09),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-21.268, 2.0, 1.83481),  # 1
        (10.807, 3.89, 1.72426),
        (-48.451, 0.99, None),
        (16.848, 3.98, 1.48749),
        (-11.812, 1.5, 1.845),  # 5
        (-96.863, 1.57, None),
        (51.75, 2.83, 1.73077),
        (-16.95, 0.75, None),
        (INF, d9, None),
        (-55.741, 2.69, 1.58547),  # 10
        (-26.559, 5.07, None),
        (-10.057, 1.4, 1.6968),
        (-109.185, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6072638A/embodiment-5")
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
