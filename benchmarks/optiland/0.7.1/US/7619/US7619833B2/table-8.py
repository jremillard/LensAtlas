"""Projection lens, 14 elements, 15.94 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (36.219, 3.36, 1.5168),  # 1
    (96.846, 0.2, None),
    (24.269, 1.2, 1.834),
    (11.797, 5.26, None),
    (2398.608, 1.2, 1.7725),  # 5
    (16.248, 3.62, None),
    (-55.221, 2.87, 1.834),
    (13.987, 7.29, 1.7725),
    (-77.881, 0.33, None),
    (201.51, 6.1, 1.80518),  # 10
    (-28.798, 6.45, None),
    (-21.387, 3.62, 1.497),
    (-17.18, 18.88, None),
    (-55.714, 2.54, 1.62299),
    (-26.573, 1.88, None),  # 15
    (-16.667, 1.0, 1.7725),
    (21.993, 5.81, 1.56883),
    (-28.48, 1.46, None),
    (52.61, 6.6, 1.497),
    (-22.687, 0.2, None),  # 20
    (60.014, 1.2, 1.834),
    (19.687, 6.77, 1.48749),
    (-134.224, 34.0, None),
    (35.0, 20.0, 1.5168),
    (INF, 0.63, None),  # 25
    (INF, 3.0, 1.48745),
    (INF, 0.6222944, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-8")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
