"""Camera lens, 7 elements, 35 mm, f/3.36. Optiland 0.7.1.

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
    (18.699, 7.0, 1.7725),  # 1
    (42.908, 1.4, None),
    (-144.309, 2.49, 1.72825),
    (18.009, 3.14, None),
    (47.519, 3.09, 1.834),  # 5
    (-71.59, 0.5, None),
    (23.917, 1.3, 1.8042),
    (173.586, 0.9, None),
    (-16.585, 0.9, 1.5934),
    (36.208, 0.6, None),  # 10
    (-148.507, 2.2, 1.7725),
    (-15.116, 0.1, None),
    (27.044, 1.0, 1.5934),
    (20.575, 23.89701, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-5-with-auxiliary-lens")
    lens.surfaces.add(index=0, thickness=distance)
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
