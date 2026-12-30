"""Mapping lens, f = 300 inches, F/20, field 40 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (2111.545104, 101.6, 1.484939),  # 1
    (2687.88609, 999.026298, None),
    (994.611854, 101.6, 1.484939),
    (1527.390773, 6.401486, None),
    (1093.061263, 46.565769, 1.693272),  # 5
    (810.718241, 867.176142, None),
    (-9096.771519, 101.6, 1.484939),
    (-1756.390188, 12.7, 1.693272),
    (-19368.841145, 2.54, None),
    (INF, 2.54, None),  # 10
    (-26452.060609, 101.6, 1.693272),
    (-4086.954361, 101.6, 1.484939),
    (-3415.286134, 73.013976, None),
    (-3148.481917, 47.120505, 1.693272),
    (-2762.00108, 38.1, None),  # 15
    (-1180.646534, 45.252716, 1.484939),
    (-1258.651001, 190.046661, None),
    (-1278.744763, 61.232085, 1.484939),
    (-1107.684373, 6440.319352, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4832472A/table-iv")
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
