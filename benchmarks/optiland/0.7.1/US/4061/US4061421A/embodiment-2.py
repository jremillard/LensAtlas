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
    (1.7817, 0.2433, 1.6516),  # 1
    (3.4447, 0.0054, None),
    (1.1695, 0.0811, 1.8061),
    (0.611, 0.3103, None),
    (1.8022, 0.0541, 1.8061),  # 5
    (0.7048, 0.1854, None),
    (7.2191, 0.1768, 1.78472),
    (-10.3874, 0.0054, None),
    (1.1716, 0.0541, 1.66755),
    (0.6349, 0.0746, None),  # 10
    (1.3307, 0.0811, 1.757),
    (0.5316, 0.614, 1.64769),
    (-0.8921, 0.1081, None),
    (-2.2067, 0.3563, 1.7432),
    (-0.8404, 0.0811, 1.80518),  # 15
    (3.2781, 0.0438, None),
    (-1.9646, 0.1351, 1.618),
    (-0.8301, 0.0054, None),
    (-8.1453, 0.1514, 1.618),
    (-1.1405, 2.000147, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4061421A/embodiment-2")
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
