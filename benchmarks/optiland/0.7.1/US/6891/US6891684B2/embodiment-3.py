"""Macro lens, f/2.8, 12 elements, to life size, embodiment 3. Optiland 0.7.1.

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
    1: (INF, 1.24705, 13.06268, 18.34951, 0.9371, 41.27716),
    2: (95.599, 4.853858, 9.456024, 9.309686, 9.519019, 41.73504),
    3: (48.931, 9.898873, 4.39846, 0.439465, 17.4228, 42.70729),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (150.67735, 1.8368, 1.612716),  # 1
        (22.57346, 9.58301, None),
        (60.27003, 4.0, 1.804398),
        (-78.90792, 0.14868, None),
        (35.74925, 4.03565, 1.651597),  # 5
        (-48.29254, 1.84764, 1.84666),
        (543.79648, d7, None),
        (-878.88216, 1.17437, 1.882997),
        (28.1888, 3.58554, None),
        (-29.85656, 2.0, 1.639999),  # 10
        (31.48063, 6.32752, 1.834807),
        (-29.80371, d12, None),
        (INF, d13, None),
        (216.27438, 3.45184, 1.603112),
        (-42.4259, 0.07499, None),  # 15
        (43.41831, 6.19788, 1.563839),
        (-38.57082, 1.12161, 1.84666),
        (1121.19301, d18, None),
        (124.88978, 1.13959, 1.772499),
        (24.60926, 1.42352, None),  # 20
        (26.02916, 3.59768, 1.761821),
        (40.26601, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891684B2/embodiment-3")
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
