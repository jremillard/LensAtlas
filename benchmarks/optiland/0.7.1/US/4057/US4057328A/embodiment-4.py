"""Reproduction lens, 8 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (43.292, 9.005, 1.658),  # 1
    (133.279, 1.334, None),
    (28.255, 8.271, 1.678),
    (52.603, 2.535, 1.783),
    (18.831, 6.337, None),  # 5
    (46.768, 3.202, 1.511),
    (71.905, 8.538, None),
    (-62.782, 3.202, 1.511),
    (-54.248, 6.337, None),
    (-19.576, 2.535, 1.74),  # 10
    (-39.883, 7.671, 1.623),
    (-23.1, 0.667, None),
    (-163.534, 5.069, 1.694),
    (-60.1, 56.19758, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4057328A/embodiment-4")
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
out["f3"] = focal_length(build(ROWS[5:7]))
out["f4"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
