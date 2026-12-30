"""Macro lens, f/2.8, 12 elements, to life size, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (INF, 1.350316, 13.0166, 16.80352, 0.917163, 37.92331),
    2: (91.165, 4.79147, 9.579496, 8.348689, 9.284323, 38.0054),
    3: (43.05, 10.1534, 4.212328, 0.4918, 17.22968, 37.9184),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (115.00772, 1.99677, 1.612716),  # 1
        (21.78411, 9.751, None),
        (85.78794, 4.0, 1.804398),
        (-72.70214, 0.15224, None),
        (32.84808, 4.91896, 1.651597),  # 5
        (-43.3562, 1.84959, 1.84666),
        (1385.45509, d7, None),
        (-166.08434, 1.37137, 1.882997),
        (31.31431, 3.7429, None),
        (-33.54624, 2.0, 1.639999),  # 10
        (31.03576, 6.53694, 1.834807),
        (-28.18164, d12, None),
        (INF, d13, None),
        (213.35815, 3.16748, 1.603112),
        (-47.37145, 0.3955, None),  # 15
        (40.25073, 5.5967, 1.563839),
        (-37.0585, 1.18309, 1.84666),
        (-1788.00383, d18, None),
        (221.14268, 1.17844, 1.772499),
        (24.51316, 0.63789, None),  # 20
        (24.58988, 3.36048, 1.761821),
        (35.80335, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891684B2/embodiment-1")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
