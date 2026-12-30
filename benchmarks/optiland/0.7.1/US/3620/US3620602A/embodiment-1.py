"""Afocal zoom attachment for a cine camera, 0.65 to 1.94 times, 7 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (2.3, 25.462),
    2: (23.7, 3.667),
}


def rows(d5, d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (44.36, 4.7, 1.62041),  # 1
        (404.16, 0.1, None),
        (41.755, 4.2, 1.62041),
        (293.2, 0.85, 1.76182),
        (57.173, d5, None),  # 5
        (-136.5, 3.0, 1.7552),
        (-29.525, 0.7, 1.62041),
        (18.19, 3.0, None),
        (66.855, 0.8, 1.62041),
        (25.053, d10, None),  # 10
        (36.93, 1.4, 1.63854),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US3620602A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_group2"] = focal_length(build(table[5:10]))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
