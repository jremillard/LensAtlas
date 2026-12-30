"""Relay lens for a head-mounted display, 8 elements, 12.218 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.61  # no value depends on it

ROWS = [  # radius, thickness, index
    (58.04366, 1.0, 1.7552),  # 1
    (19.02574, 38.720647, None),
    (-12080.52179, 1.0, 1.48749),
    (11.1963, 1.522859, None),
    (21.28936, 1.0, 1.6727),  # 5
    (10.10267, 2.372624, 1.744),
    (-23.76406, 11.463429, None),
    (-256.7472, 1.0, 1.7552),
    (18.89849, 4.518314, 1.48749),
    (-14.81502, 16.623492, None),  # 10
    (22.49878, 9.00451, 1.55232),
    (-15.87987, 1.0, 1.7552),
    (INF, 0.8528578, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5436765A/embodiment-1-relay")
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
out["F_2"] = focal_length(build(ROWS[0:2]))
out["F_1"] = None  # this program cannot calculate it
print(json.dumps(out))
