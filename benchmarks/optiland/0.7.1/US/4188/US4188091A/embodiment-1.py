"""Telescope objective with mirrors for 100 mm, F/8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (51.642, 2.201, 1.72),  # 1
    (86.371, 13.209, None),
    (-32.376, 1.761, 1.56384),
    (-48.693, -1.761, "mirror"),
    (-32.376, -13.209, None),  # 5
    (86.371, -2.201, 1.72),
    (51.642, -0.4, None),
    (-23.181, -0.781, 1.56444),
    (-29.039, 0.781, "mirror"),
    (-23.181, 0.4, None),  # 10
    (51.642, 2.201, 1.72),
    (86.371, 9.006, None),
    (-10.258, 0.3, 1.713),
    (803.637, 3.903, 1.64769),
    (-32.376, 1.761, 1.56384),  # 15
    (-48.693, 10.78639, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188091A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
