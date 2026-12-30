"""Telescope with image stabilizer, 12 x 42. Optiland 0.7.1.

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
    (111.3414, 6.5, 1.58913),  # 1
    (-94.7215, 2.0, 1.6398),
    (-2680.0, 24.33875, None),
    (47.69163, 2.0, 1.66755),
    (29.61308, 7.0, 1.618),  # 5
    (289.2566, 18.02091, None),
    (-2184.3, 3.0, 1.62004),
    (-87.1396, 1.5, 1.618),
    (35.7976, 7.6517, None),
    (INF, 50.0, 1.56883),  # 10
    (INF, 1.2, None),
    (INF, 41.0, 1.56883),
    (INF, 10.0, None),
    (-90.0, 1.5, 1.5168),
    (41.78046, 8.99949, None),  # 15
    (INF, 9.087886, None),
    (-90.0, 6.0, 1.5168),
    (-20.0545, 0.2, None),
    (369.963, 1.5, 1.84666),
    (20.49168, 8.0, 1.6968),  # 20
    (-44.9397, 0.2, None),
    (18.93301, 5.0, 1.62041),
    (150.0, 17.46637, None),
    (INF, 0.0, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US10423004B2/example-3")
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
