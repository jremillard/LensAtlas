"""Macro lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12
    1: (INF, 4.519, 72.153277),
    2: (129.518537, 17.798, 153.723637),
}


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (72.308, 9.75, 1.49782),  # 1
        (54.0, 13.202, None),
        (54.598, 6.491, 1.83481),
        (-377.813, 6.293, None),
        (-84.803, 2.925, 1.63636),  # 5
        (42.24, 12.704, None),
        (77.489, 5.978, 1.804),
        (-99.689, d8, None),
        (-384.029, 5.464, 1.80518),
        (63.526, 15.6, None),  # 10
        (241.955, 13.65, 1.7725),
        (-83.96, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4772108A/example-1")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
