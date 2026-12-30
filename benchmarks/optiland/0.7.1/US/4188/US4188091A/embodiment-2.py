"""Telescope objective with mirrors for 100 mm, F/7.4. Optiland 0.7.1.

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
    (33.247, 2.0, 1.51821),  # 1
    (56.014, 13.0, None),
    (-29.907, 1.8, 1.51633),
    (-46.175, -1.8, "mirror"),
    (-29.907, -12.0, None),  # 5
    (-21.739, -1.0, 1.58215),
    (56.014, -2.0, 1.51821),
    (33.247, -0.6, 1.58904),
    (-26.574, 0.6, "mirror"),
    (33.247, 2.0, 1.51821),  # 10
    (56.014, 1.0, 1.58215),
    (-21.739, 8.0, None),
    (-9.746, 4.0, 1.6516),
    (-29.907, 1.8, 1.51633),
    (-46.175, 10.88824, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4188091A/embodiment-2")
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
