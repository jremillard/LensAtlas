"""Telescope, 5 elements, angular magnification 8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (53.287, 4.2, 1.51633),  # 1
    (-40.6379, 1.5, 1.62045),
    (-157.1044, 15.8426, None),
    (INF, 45.915, 1.5231),
    (INF, 1.9, None),  # 5
    (INF, 45.915, 1.5231),
    (INF, 15.5, None),
    (279.7727, 1.2, 1.7847),
    (11.1726, 6.0, 1.58313),
    (-13.7884, 0.25, None),  # 10
    (13.6542, 4.0, 1.58913),
    (-37.7519, 11.0, None),
    (INF, -1000.138, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5598296A/embodiment-1-fig-5")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
out["fob"] = focal_length(build(ROWS[0:3]))
out["foc"] = focal_length(build(ROWS[7:12]))
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
