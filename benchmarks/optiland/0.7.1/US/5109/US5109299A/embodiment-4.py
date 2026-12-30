"""Zoom lens, 7 elements, 39.37 to 73.352 mm, f/4 to 7.453. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (11.149, 8.015),
    2: (4.791, 22.716),
    3: (0.284, 42.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -7.6641e-06, 1.8777e-07, -1.8097e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.8903, 2.9999, 1.61272),  # 1
        (137.7096, 1.3977, None),
        (-19.7917, 2.1268, 1.834),
        (42.6413, 2.3807, None),
        (-398.6859, 2.9998, 1.49831),  # 5
        (-14.8689, 0.1498, None),
        (35.7759, 2.6999, 1.54072),
        (-47.1805, 3.64, None),
        (INF, d9, None),
        (-112.5633, 2.9997, 1.5005),  # 10
        (-21.7957, 0.1995, None),
        (-40.7167, 1.3497, 1.5005),
        (108.9122, 5.3868, None),
        (-13.8486, 1.5999, 1.691),
        (-48.4057, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5109299A/embodiment-4")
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
