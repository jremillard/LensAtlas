"""Telephoto lens, 7 elements, 292.9 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d9, d12
    1: (INF, 85.19, 5.59, 111.504269),
    2: (5717.69, 69.52, 21.26, 111.504747),
}


def rows(d6, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (129.583, 21.42, 1.43387),  # 1
        (-174.706, 14.61, None),
        (-144.791, 4.03, 1.7859),
        (-1277.754, 10.2, None),
        (220.517, 16.28, 1.48749),  # 5
        (-711.03, d6, None),
        (97.188, 7.0, 1.7),
        (334.272, 1.0, 1.7552),
        (141.938, d9, None),
        (72.375, 4.5, 1.72151),  # 10
        (137.114, 1.0, 1.6935),
        (46.221, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4068929A/embodiment-iv")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
