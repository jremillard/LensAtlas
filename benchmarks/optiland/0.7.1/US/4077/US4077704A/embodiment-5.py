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
    (0.8161, 0.1625, 1.60018),  # 1
    (7.5383, 0.0132, None),
    (0.5258, 0.3164, 1.72309),
    (0.2666, 0.3424, None),
    (-0.2763, 0.2347, 1.60018),  # 5
    (-0.4057, 0.0563, None),
    (-11.4344, 0.227, 1.60018),
    (-0.7658, 0.0602, None),
    (0.6254, 0.367, 1.72309),
    (2.8161, 0.212, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4077704A/embodiment-5")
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
