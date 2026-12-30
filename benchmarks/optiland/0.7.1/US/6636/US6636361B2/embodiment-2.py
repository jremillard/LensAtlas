"""Zoom projection lens, 12 elements, 37.3 to 44.4 mm, f/2 to 2.18. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d16, d21, d31
    1: (10.37, 10.04, 10.02, 0.5, 1.550497),
    2: (0.97, 10.73, 11.47, 7.76, 1.553029),
}


def rows(d6, d12, d16, d21, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (157.395, 1.6, 1.589),  # 1
        (25.163, 6.08, None),
        (-102.498, 1.5, 1.487),
        (56.881, 0.2, None),
        (39.594, 4.31, 1.783),  # 5
        (2573.684, d6, None),
        (69.32, 1.5, 1.847),
        (34.035, 0.15, None),
        (35.637, 4.48, 1.773),
        (-190.134, 0.15, None),  # 10
        (39.481, 3.02, 1.834),
        (104.382, d12, None),
        (57.105, 3.01, 1.785),
        (-55.552, 0.15, None),
        (-64.241, 0.95, 1.589),  # 15
        (21.557, d16, None),
        (-16.8, 1.54, 1.727),
        (71.163, 8.34, 1.487),
        (-24.0, 0.15, None),
        (-355.073, 5.0, 1.658),  # 20
        (-39.798, d21, None),
        (82.703, 6.07, 1.744),
        (-88.273, 10.5, None),
        (INF, 26.0, 1.516),
        (INF, 0.0, None),  # 25
        (INF, 0.8, 1.76),
        (INF, 0.0, None),
        (INF, 0.2, 1.5),
        (INF, 0.0, None),
        (INF, 2.3, 1.49),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6636361B2/embodiment-2")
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
