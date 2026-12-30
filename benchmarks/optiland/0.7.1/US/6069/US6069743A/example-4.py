"""Zoom lens, 10 elements, 5 to 50 mm, f/2.8 to 3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d13, d17, d20, d24
    1: (1.0, 24.141, 7.886, 3.006, 3.287, 1.996942),
    2: (15.236, 9.905, 5.198, 3.15, 5.82, 1.985116),
    3: (24.141, 1.0, 1.0, 7.317, 5.852, 2.006871),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 2.19617e-10, 3.64896e-13, -8.6969e-16),
    14: (0.0, -0.00028489, -2.6376e-06, -7.497e-08),
    20: (0.0, 0.00021409, 8.4026e-07, -1.2058e-07),
}  # fmt: skip


def rows(d6, d12, d13, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (81.42, 1.4, 1.84666),  # 1
        (42.104, 5.7, 1.48749),
        (-102.355, 0.15, None),
        (27.966, 3.6, 1.72916),
        (71.43612, 0.0, 1001.0),  # 5
        (71.43781, d6, None),
        (63.499, 0.9, 1.83481),
        (8.6, 4.0, None),
        (-19.067, 0.9, 1.51742),
        (8.997, 0.6, None),  # 10
        (10.458, 2.5, 1.84666),
        (46.41, d12, None),
        (INF, d13, None),
        (7.061, 3.3, 1.51633),
        (-51.879, 0.15, None),  # 15
        (11.101, 0.9, 1.69895),
        (6.07, d17, None),
        (8.277, 0.9, 1.84666),
        (5.947, 5.7, 1.48749),
        (1101.229, d20, None),  # 20
        (INF, 2.0, 1.54771),
        (INF, 1.0, None),
        (INF, 1.0, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-4")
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
