"""Zoom projection lens, 30.8 to 36.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20
    1: (7.41, 8.9, 0.7, 7.58, 0.65),
    2: (1.22, 7.26, 4.66, 6.74, 5.37),
}


def rows(d6, d11, d13, d15, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (48.958, 1.8, 1.524),  # 1
        (20.0, 8.58, None),
        (-84.682, 1.55, 1.518),
        (35.33, 1.28, None),
        (34.049, 3.3, 1.839),  # 5
        (70.917, d6, None),
        (52.275, 5.08, 1.839),
        (-123.814, 0.15, None),
        (46.987, 6.62, 1.839),
        (-34.604, 1.35, 1.854),  # 10
        (142.365, d11, None),
        (414.262, 2.61, 1.489),
        (-67.74, d13, None),
        (43.584, 1.0, 1.625),
        (21.111, d15, None),  # 15
        (-13.764, 1.45, 1.854),
        (69.046, 8.0, 1.605),
        (-20.352, 0.15, None),
        (746.047, 6.03, 1.699),
        (-37.707, d20, None),  # 20
        (82.906, 6.06, 1.812),
        (-94.973, 5.0, None),
        (INF, 30.03, 1.518),
        (INF, 2.862857, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7016118B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
