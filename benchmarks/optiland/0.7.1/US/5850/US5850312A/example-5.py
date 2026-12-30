"""Zoom lens, 6 elements, 36.2 to 76.4 mm, f/4.7 to 8.24. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d13
    1: (3.53, 12.39, 8.971945),
    2: (2.93, 5.77, 28.371168),
    3: (2.22, 2.29, 49.870893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.5313, -9.2894e-05, -7.0841e-07, -7.3431e-10, -2.2903e-11),
}  # fmt: skip


def rows(d2, d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.608, 2.0, 1.49241),  # 1
        (21.259, d2, None),
        (1007.218, 4.96, 1.69895),
        (20.203, 1.07, None),
        (25.595, 5.23, 1.67),  # 5
        (-15.361, 1.0, None),
        (INF, d7, None),
        (-37.603, 2.88, 1.62004),
        (-16.955, 0.11, None),
        (-28.166, 1.2, 1.7725),  # 10
        (-56.918, 3.75, None),
        (-14.617, 1.8, 1.6968),
        (-215.542, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-5")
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
