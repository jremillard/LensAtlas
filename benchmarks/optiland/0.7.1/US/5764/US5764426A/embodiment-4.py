"""Zoom lens for reproduction, magnification -0.1890 to -0.3780. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 2.0  # of the object

POSITIONS = {  # d2, d6, d16, d18
    1: (230.2897, 29.7051, 28.5829, 1.200496),
    2: (235.1693, 15.2261, 38.1824, 1.200498),
    3: (230.0, 2.1, 56.4779, 1.200884),
}


def rows(d2, d6, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 3.0, 1.52428),  # 1
        (INF, d2, None),
        (217.3806, 1.2, 1.80086),
        (28.4034, 6.8, None),
        (34.6976, 3.4, 1.76168),  # 5
        (67.6395, d6, None),
        (51.1099, 2.8, 1.77074),
        (-75.1121, 0.1, None),
        (21.2438, 6.8, 1.49926),
        (-38.6473, 2.0, 1.80945),  # 10
        (24.6119, 3.5, None),
        (INF, 12.57, None),
        (-465.9257, 2.75, 1.79192),
        (-31.6905, 11.0, None),
        (-19.5524, 1.5, 1.6998),  # 15
        (-46.6133, d16, None),
        (INF, 0.8, 1.52428),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764426A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
