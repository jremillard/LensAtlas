"""Zoom lens, 7 elements, 4.5269 to 12.88328 mm, f/2.5234 to 4.5401. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.72422, 2.0, 1.2),
    2: (5.33805, 8.5431, 0.6),
    3: (1.5, 13.63534, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00032314, 8.4338e-06, -2.1412e-07),
    6: (0.0, -0.001299, -7.1492e-06, -5.0874e-06),
    13: (0.0, -0.00050625, 1.8104e-05, -8.0922e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (1364.8623, 0.7, 1.7725),  # 1
        (7.7562, 2.7, None),
        (9.1332, 1.6, 1.84666),
        (12.6368, d4, None),
        (INF, 1.2, None),  # 5
        (4.5764, 1.7, 1.8061),
        (-12.3191, 0.6, 1.84666),
        (-29.2855, 0.2, None),
        (10.1774, 0.6, 1.84666),
        (3.2791, d10, None),  # 10
        (-22.445, 1.5, 1.48749),
        (-8.107, d12, None),
        (12.7877, 1.5, 1.58913),
        (-100.0, 0.5, None),
        (INF, 1.6, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.1975, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-5")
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
