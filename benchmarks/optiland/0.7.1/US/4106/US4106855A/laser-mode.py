"""Seeker mirror lens for a camera and a laser detector at once, 76 mm laser path at 1.06 um. Optiland 0.7.1.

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
    (107.95, 6.35, 1.507),  # 1
    (101.6, 21.59, None),
    (211.9884, 17.78, 1.602),
    (355.4222, 26.67, None),
    (-98.298, 7.493, 1.602),  # 5
    (-98.298, 16.8148, None),
    (-125.5268, 9.5758, 1.569),
    (-170.18, -9.5758, "mirror"),
    (-125.5268, -16.8148, None),
    (-98.298, -7.493, 1.602),  # 10
    (-98.298, -16.8148, None),
    (-101.6, -5.08, 1.507),
    (-44.45, -0.508, None),
    (-17.0942, -9.906, 1.774),
    (-14.2748, -13.97, None),  # 15
    (INF, -1.016, 1.507),
    (INF, -3.302, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4106855A/laser-mode")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
