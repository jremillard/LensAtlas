"""Camera lens, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.9603, 0.2435, 1.6516),  # 1
    (3.6956, 0.0054, None),
    (1.3287, 0.0812, 1.8061),
    (0.6476, 0.3884, None),
    (1.2674, 0.0541, 1.8061),  # 5
    (0.6552, 0.1477, None),
    (6.2049, 0.1823, 1.78472),
    (-10.4225, 0.0054, None),
    (1.1, 0.0541, 1.6675),
    (0.5763, 0.0741, None),  # 10
    (1.4141, 0.0812, 1.757),
    (0.5532, 0.5843, 1.64769),
    (-0.7845, 0.1055, None),
    (-1.6733, 0.3706, 1.7432),
    (-0.7836, 0.0812, 1.80518),  # 15
    (3.7807, 0.0438, None),
    (-1.9328, 0.1353, 1.618),
    (-0.7769, 0.0054, None),
    (-5.9327, 0.1515, 1.618),
    (-1.173, 2.015352, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4061421A/embodiment-1")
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
out["bf"] = focus(lens)
print(json.dumps(out))
