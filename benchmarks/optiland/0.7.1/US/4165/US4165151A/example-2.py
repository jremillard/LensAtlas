"""Catadioptric telephoto lens with a small mirror, by Canon. Optiland 0.7.1.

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
    (111.596, 1.6, 1.51633),  # 1
    (-395.3, 18.595, None),
    (-39.272, 1.6, 1.51633),
    (-59.747, -1.6, "mirror"),
    (-39.272, -16.395, None),  # 5
    (24.903, -0.8, 1.51633),
    (20.602, -0.4, None),
    (-39.052, 0.4, "mirror"),
    (20.602, 0.8, 1.51633),
    (24.903, 15.595, None),  # 10
    (-10.218, 0.8, 1.51633),
    (-39.272, 1.6, 1.51633),
    (-59.747, 0.8, 1.8061),
    (-21.595, 13.29662, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4165151A/example-2")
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
