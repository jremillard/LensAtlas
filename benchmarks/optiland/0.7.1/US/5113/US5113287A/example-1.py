"""Zoom lens, 9 elements, 39 to 83 mm, f/3.2 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d9, d17
    1: (14.34, 7.264728),
    2: (3.76, 49.261766),
}


def rows(d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (20.88, 2.16, 1.68893),  # 1
        (52.26, 1.92, None),
        (-19.53, 5.0, 1.834),
        (19.53, 3.1, 1.51633),
        (-38.66, 0.4, None),  # 5
        (82.89, 2.67, 1.58913),
        (-23.9, 0.15, None),
        (195.42, 2.3, 1.58913),
        (-32.86, d9, None),
        (-38.9, 2.43, 1.68893),  # 10
        (-20.89, 3.9, None),
        (-18.66, 1.58, 1.713),
        (-83.12, 2.35, None),
        (-21.99, 1.3, 1.713),
        (-46.96, 0.56, None),  # 15
        (-37.0, 1.3, 1.62299),
        (-66.4, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-1")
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
