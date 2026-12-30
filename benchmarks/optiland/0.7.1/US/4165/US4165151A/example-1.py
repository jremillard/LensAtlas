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
    (79.634, 1.6, 1.51633),  # 1
    (688.07, 18.239, None),
    (-39.82, 1.6, 1.51633),
    (-59.081, -1.6, "mirror"),
    (-39.82, -16.039, None),  # 5
    (22.407, -0.6, 1.51633),
    (19.589, -0.6, None),
    (-38.555, 0.6, "mirror"),
    (19.589, 0.6, 1.51633),
    (22.407, 15.239, None),  # 10
    (-10.218, 0.8, 1.51633),
    (-39.82, 1.6, 1.51633),
    (-59.081, 0.6, 1.8061),
    (-20.933, 13.85278, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4165151A/example-1")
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
