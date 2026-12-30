"""Zoom lens, 10 elements, 41.635 to 79.203 mm, f/4.03 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18, d20
    1: (25.41124, 8.50475, 1.02639, 49.6773),
    2: (12.32584, 9.71815, 11.94699, 49.67449),
    3: (1.97394, 11.54295, 28.37009, 49.67391),
}


def rows(d6, d11, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (71.4, 1.6, 1.6516),  # 1
        (18.7, 8.3, None),
        (-93.3, 1.1, 1.6968),
        (206.86, 0.5, None),
        (31.1, 3.3, 1.68893),  # 5
        (80.8811, d6, None),
        (27.24, 3.8, 1.6228),
        (-41.0, 1.0, 1.72342),
        (-176.15, 1.0, None),
        (21.3, 1.0, 1.7552),  # 10
        (15.8899, d11, None),
        (INF, 0.5, None),
        (15.36, 4.0, 1.54814),
        (115.2212, 1.0, None),
        (-118.5, 6.0, 1.7495),  # 15
        (15.624, 1.5, None),
        (29.5, 4.5, 1.67003),
        (-66.4454, d18, None),
        (78.2, 1.5, 1.64),
        (55.1518, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5668668A/embodiment-14")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_G1"] = focal_length(build(table[0:6]))
print(json.dumps(out))
