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
    (9.6126, 0.0039, None),
    (1.7523, 0.0818, 1.618),
    (0.5683, 0.2531, None),
    (2.3818, 0.06, 1.63854),  # 5
    (0.7262, 0.1404, None),
    (-325.4129, 0.2378, 1.76182),
    (-4.9327, 0.005, None),
    (0.9649, 0.0633, 1.7745),
    (0.6444, 0.1039, None),  # 10
    (0.8746, 0.2905, 1.70154),
    (-41.6475, 0.02, None),
    (3.0291, 0.0969, 1.56873),
    (-8.2265, 0.1324, None),
    (2.676, 0.0662, 1.80518),  # 15
    (1.206, 0.0807, None),
    (-9.2062, 0.05, 1.8075),
    (0.9022, 0.2, 1.60311),
    (-1.0544, 0.0039, None),
    (-5.5427, 0.13, 1.618),  # 20
    (-0.9747, 1.75, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3981563A/table-11")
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
