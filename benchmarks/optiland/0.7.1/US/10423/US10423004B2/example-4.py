"""Telescope with image stabilizer, 12 x 20. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (108.6172, 3.0, 1.58913),  # 1
    (-46.2598, 1.0, 1.62004),
    (-494.442, 11.97135, None),
    (43.62804, 1.0, 1.6727),
    (27.08974, 3.0, 1.67),  # 5
    (429.718, 12.22934, None),
    (-800.0, 2.0, 1.6727),
    (-33.3302, 1.0, 1.67),
    (35.27626, 15.0, None),
    (INF, 50.0, 1.56883),  # 10
    (INF, 1.2, None),
    (INF, 41.0, 1.56883),
    (INF, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (31.53715, 6.65991, None),  # 15
    (INF, 8.011748, None),
    (-90.0, 4.0, 1.5168),
    (-18.8259, 0.2, None),
    (193.0207, 1.5, 1.84666),
    (18.62844, 6.0, 1.6968),  # 20
    (-35.0506, 0.2, None),
    (17.5, 4.0, 1.62041),
    (133403.0, 13.97049, None),
    (INF, 0.0, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US10423004B2/example-4")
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
out["f_objective"] = focal_length(build(ROWS[0:13]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
