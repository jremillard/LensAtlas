"""Video disc reading lens, five single glasses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.9144, 0.2232, 1.61656),  # 1
    (11.1307, 0.0833, None),
    (0.4211, 0.3079, 1.69426),
    (0.2095, 0.2681, None),
    (-0.2656, 0.2789, 1.69426),  # 5
    (-0.4027, 0.1154, None),
    (1.0976, 0.1969, 1.51463),
    (-0.9794, 0.025, None),
    (0.5232, 0.2825, 1.51463),
    (INF, 0.175, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4077704A/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_third"] = focal_length(build(ROWS[4:6]))
out["f_fourth"] = focal_length(build(ROWS[2:4]))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
