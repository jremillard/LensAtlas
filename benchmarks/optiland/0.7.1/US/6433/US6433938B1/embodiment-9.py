"""Zoom lens, 13 elements, 28.972 to 135.21 mm, f/4.75 to 7.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (0.9, 17.238, 6.642, 41.521481),
    2: (14.434, 8.57, 2.995, 57.416608),
    3: (26.247, 0.761, 0.819, 71.69622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -6.836e-05, -6.8001e-08, -2.5352e-09, 1.6368e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (102.286, 2.7, 1.80518),  # 1
        (44.313, 7.0, 1.48749),
        (-486.799, 0.2, None),
        (38.783, 4.8, 1.65844),
        (189.121, d5, None),  # 5
        (346.854, 1.6, 1.7725),
        (14.581, 4.3, None),
        (-83.457, 1.55, 1.72916),
        (25.335, 0.15, None),
        (20.816, 3.45, 1.84666),  # 10
        (-331.085, 0.9, None),
        (-39.77, 1.3, 1.7725),
        (-966.613, d13, None),
        (INF, 1.0, None),
        (21.806, 2.8, 1.48749),  # 15
        (-64.815, 0.2, None),
        (38.125, 2.8, 1.48749),
        (-237.613, 0.8, None),
        (-26.123, 1.54, 1.80809),
        (-70.981, d20, None),  # 20
        (36.677, 5.0, 1.51633),
        (-29.757, 3.913, None),
        (-169.606, 0.05, 1.52288),
        (-100.0, 1.65, 1.7859),
        (54.197, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433938B1/embodiment-9")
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
