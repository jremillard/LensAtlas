"""Zoom lens, 8 elements, 29 to 77.39 mm, f/3.6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (3.9, 11.44, 8.1),
    2: (7.27, 5.53, 27.6),
    3: (10.48, 2.47, 51.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.1014234e-06, 1.8285133e-09, -7.7801825e-12),
    10: (0.0, 5.5216448e-05, 3.6450519e-07, -9.2039024e-10),
    11: (0.0, 5.022295e-05, 2.0250687e-07, 5.3626768e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-42.988, 1.5, 1.834),  # 1
        (90.498, 2.88, None),
        (52.111, 4.0, 1.6968),
        (-29.362, d4, None),
        (-16.814, 1.5, 1.73077),  # 5
        (27.555, 2.67, 1.80518),
        (-74.154, 3.56, None),
        (15.613, 2.3, 1.80518),
        (9.481, 6.44, 1.58913),
        (-20.364, d10, None),  # 10
        (-25.577, 3.4, 1.68893),
        (-15.02, 2.7, None),
        (-10.02, 1.4, 1.7725),
        (-125.86, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5343329A/example-1")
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
