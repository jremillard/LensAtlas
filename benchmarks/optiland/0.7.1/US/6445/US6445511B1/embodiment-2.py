"""Telephoto lens, 8 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.4457, 0.06373, 1.497),  # 1
    (-3.8818, 0.0041, None),
    (0.2791, 0.04598, 1.618),
    (-1.688, 0.01676, 1.65412),
    (0.365, 0.00354, None),  # 5
    (0.1756, 0.01742, 1.72342),
    (0.1476, 0.0479, None),
    (0.4521, 0.02395, 1.6727),
    (-1.0754, 0.01437, 1.83481),
    (0.3345, 0.13012, None),  # 10
    (INF, 0.04208, None),
    (-0.2921, 0.01197, 1.6134),
    (0.443, 0.0187, None),
    (0.7211, 0.05253, 1.713),
    (-0.2671, 0.52566, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6445511B1/embodiment-2")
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
