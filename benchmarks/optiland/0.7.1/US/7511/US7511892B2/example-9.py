"""Magnifying endoscope objective, 10 elements, up to 3.05 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.069  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d13
    1: (17.522, 2.245, 2.936, 0.689),
    2: (0.65, 1.781, 2.73, 1.359),
    3: (0.02, 0.419, 0.418, 5.033),
}


def rows(d7, d10, d13):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, 0.48, 1.88814),  # 1
        (1.2121, 1.042, None),
        (INF, 0.43, 1.52498),
        (INF, 0.282, None),
        (2.6508, 0.995, 1.73234),  # 5
        (-2.1247, 0.226, 1.70442),
        (1.8097, d7, None),
        (6.0358, 0.746, 1.77621),
        (-2.6191, 0.226, 1.85504),
        (-3.8066, d10, None),  # 10
        (3.141, 0.791, 1.88815),
        (18.8883, 0.068, None),
        (INF, d13, None),
        (-6.2159, 0.204, 1.9343),
        (1.3555, 0.696, 1.48915),  # 15
        (1.7117, 0.313, None),
        (2.4076, 0.562, 1.88815),
        (461.5298, 0.145, None),
        (-7.4063, 0.678, 1.85504),
        (-3.1809, 0.271, None),  # 20
        (INF, 0.6, 1.51564),
        (INF, 0.2, None),
        (INF, 0.4, 1.51825),
        (INF, 0.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-9")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
