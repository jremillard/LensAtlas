"""Endoscope objective, 6 elements, 1.072 to 1.056 mm, f/5.94 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.053  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.173, 0.7325),
    2: (0.4809, 0.4246),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.32, 1.883),  # 1
        (0.9087, 0.7537, None),
        (-1.293, 0.48, 1.883),
        (-1.5764, d4, None),
        (1.4374, 0.54, 1.883),  # 5
        (1.5329, d6, None),
        (INF, 0.191, None),
        (2.6879, 1.06, 1.51633),
        (-2.6879, 0.7537, None),
        (2.8896, 1.2, 1.48749),  # 10
        (-1.4034, 0.42, 1.92286),
        (-2.6879, 0.9999, None),
        (INF, 0.6, 1.521),
        (INF, 0.5, 1.51633),
        (INF, 0.01, 1.513),  # 15
        (INF, 0.5, 1.61062),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568726B2/example-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
