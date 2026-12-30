"""Telescope with image stabilizer, 12 x 32. Optiland 0.7.1.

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
    (117.7685, 5.0, 1.58913),  # 1
    (-54.8811, 1.7, 1.6398),
    (-409.448, 3.20003, None),
    (45.11286, 1.0, 1.64769),
    (30.2561, 5.0, 1.67),  # 5
    (226.0765, 15.0, None),
    (334.1271, 2.0, 1.64769),
    (-52.278, 1.0, 1.67),
    (32.58083, 18.0, None),
    (INF, 50.0, 1.56883),  # 10
    (INF, 1.2, None),
    (INF, 41.0, 1.56883),
    (INF, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (36.45254, 7.958721, None),  # 15
    (INF, 8.11424, None),
    (-90.0, 4.0, 1.5168),
    (-19.63, 0.2, None),
    (3147.821, 1.5, 1.84666),
    (18.64506, 8.0, 1.6968),  # 20
    (-32.7346, 0.2, None),
    (17.5, 5.0, 1.62041),
    (237.0839, 15.12728, None),
    (INF, 0.0, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US10423004B2/example-2")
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
