"""Camera lens, 11 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.9788, 0.185, 1.6968),  # 1
    (9.6129, 0.0039, None),
    (1.7958, 0.0818, 1.618),
    (0.5577, 0.2531, None),
    (1.7907, 0.06, 1.61762),  # 5
    (0.6315, 0.1404, None),
    (19.2253, 0.2017, 1.76182),
    (-5.3552, 0.005, None),
    (1.1379, 0.0633, 1.7745),
    (0.6569, 0.1039, None),  # 10
    (0.912, 0.2986, 1.70154),
    (-12.0444, 0.02, None),
    (4.9086, 0.1064, 1.5725),
    (-2.537, 0.1535, None),
    (7.7947, 0.0678, 1.80518),  # 15
    (1.2044, 0.0807, None),
    (35.2347, 0.1194, 1.618),
    (-0.8918, 0.0039, None),
    (-7.117, 0.05, 1.7995),
    (1.0228, 0.2, 1.60311),  # 20
    (-1.0394, 1.75, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-7")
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
