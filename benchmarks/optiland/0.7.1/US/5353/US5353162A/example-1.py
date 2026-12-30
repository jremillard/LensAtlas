"""Zoom lens, 8 elements, 36.1 to 68 mm, f/3.9 to 7.4. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (6.68, 11.238627),
    2: (3.96, 22.905472),
    3: (2.09, 38.022433),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 3.2056853e-05, -3.5678084e-08, 1.8623107e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.875, 1.65, 1.73077),  # 1
        (26.528, 1.61, None),
        (-16.859, 1.2, 1.76182),
        (-55.664, 2.95, None),
        (230.952, 2.23, 1.57501),  # 5
        (-21.621, 0.1, None),
        (47.987, 3.5, 1.58144),
        (-9.78, 1.5, 1.84666),
        (-16.621, d9, None),
        (-32.315, 2.45, 1.80518),  # 10
        (-15.515, 1.98, None),
        (-15.874, 1.35, 1.834),
        (-92.008, 3.02, None),
        (-10.988, 1.43, 1.834),
        (-27.147, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353162A/example-1")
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
