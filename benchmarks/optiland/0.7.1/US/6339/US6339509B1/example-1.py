"""Zoom lens, 7 elements, 39.9 to 142.5 mm, f/5.9 to 12.01. Optiland 0.7.1.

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
    1: (1.3, 15.7443, 10.258648),
    2: (6.5074, 6.9569, 36.678003),
    3: (14.8317, 0.8, 71.019843),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (1.5351, 3.3673e-05, 1.2901e-06, -4.2454e-08, 8.5829e-10),
    9: (-1.0338, 4.9416e-05, 1.8617e-06, -7.7015e-08, 1.5279e-09),
    10: (10.0, 1.9481e-05, 1.1381e-06, -2.1373e-08, 1.0299e-10),
    11: (0.1282, -3.8424e-05, 1.2406e-06, -2.3479e-08, 8.1913e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (32.8698, 3.1, 1.497),  # 1
        (-40.0414, 0.8, 1.64769),
        (-93.7341, d3, None),
        (-17.0426, 0.8, 1.83481),
        (92.843, 3.0, 1.56732),  # 5
        (-25.6159, 5.0, None),
        (INF, 1.0, None),
        (38.6993, 2.15, 1.5145),
        (-18.4256, d9, None),
        (1263.7879, 2.5, 1.68893),  # 10
        (-38.0314, 4.0, None),
        (-11.8899, 1.0, 1.8155),
        (-1902.7573, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339509B1/example-1")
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
