"""US12656589B2/example-3: microscope objective, 18 elements, 100 mm, NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius, thickness, index
    (22.197, 3.188, 1.762),  # 1
    (14867.0, 0.1, None),
    (17.827, 3.682, 1.434),
    (-91.448, 0.8, 1.738),
    (8.016, 4.852, 1.434),  # 5
    (125.539, 0.1, None),
    (8.784, 3.279, 1.498),
    (25.301, 1.488, 1.738),
    (9.461, 3.626, None),
    (-16.759, 2.21, 1.738),  # 10
    (-11.32, 0.1, None),
    (3.982, 3.848, 1.498),
    (2.077, 2.986, None),
    (-2.404, 2.878, 1.883),
    (-3.751, 0.1, None),  # 15
    (94.513, 1.371, 1.498),
    (-7.302, 0.1, None),
    (8.6, 1.49, 1.498),
    (-23.958, 0.1, None),
    (4.451, 1.564, 1.569),  # 20
    (14.658, 0.1, None),
    (2.621, 1.486, 1.883),
    (2.801, 2.299, None),
    (-1.942, 1.73, 1.883),
    (-2.793, 0.1, None),  # 25
    (85.753, 2.321, 1.498),
    (-8.391, 9.171, None),
    (-51.391, 1.773, 1.861),
    (-19.374, 0.1, None),
    (24.265, 3.053, 1.861),  # 30
    (-26.964, 1.284, None),
    (-16.5, 1.0, 1.755),
    (INF, 3.391, None),
    (INF, -0.3078, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12656589B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[15:32]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:15]).paraxial.f2())
print(json.dumps(out))
