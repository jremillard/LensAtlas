"""Telephoto lens, 16 elements, 392 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (154.557, 14.23, 1.59522),  # 1
    (679.875, 120.54, None),
    (94.858, 14.3, 1.437),
    (-305.077, 0.17, None),
    (-287.52, 1.5, 1.8061),  # 5
    (74.517, 2.79, None),
    (74.499, 11.84, 1.437),
    (INF, 17.88, None),
    (67.131, 5.78, 1.89286),
    (126.369, 1.51, None),  # 10
    (70.332, 2.0, 1.834),
    (40.254, 10.32, 1.437),
    (136.354, 6.96, None),
    (INF, 5.0, None),
    (-565.896, 1.6, 1.618),  # 15
    (60.047, 36.49, None),
    (100.609, 1.4, 1.89286),
    (65.898, 7.56, 1.51742),
    (-93.94, 1.0, None),
    (93.498, 5.02, 1.8061),  # 20
    (-121.171, 1.2, 1.53775),
    (36.544, 5.43, None),
    (-82.448, 1.2, 1.72916),
    (68.589, 3.01, None),
    (137.981, 4.68, 1.65412),  # 25
    (-1080.069, 6.25, None),
    (71.025, 10.18, 1.72047),
    (-58.624, 1.5, 1.8081),
    (-358.198, 7.77, None),
    (INF, 2.2, 1.51633),  # 30
    (INF, 60.7, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10718929B2/data-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
