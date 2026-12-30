"""Camera lens, 9 elements, 6.058 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

ROWS = [  # radius, thickness, index
    (24.40306, 3.26, 1.5168),  # 1
    (63.05897, 0.1, None),
    (14.60638, 3.05, 1.717),
    (6.13344, 3.02, None),
    (INF, 0.96, 1.71299),  # 5
    (7.03931, 6.19, None),
    (17.01929, 3.0, 1.79952),
    (-41.00492, 5.57, None),
    (INF, 2.21, None),
    (-56.84401, 2.34, 1.52249),  # 10
    (-14.49878, 0.1, None),
    (60.92479, 2.98, 1.497),
    (-7.135, 0.81, 1.78472),
    (-17.42915, 0.1, None),
    (14.2705, 2.88, 1.71299),  # 15
    (-33.475, 0.85, 1.76182),
    (INF, 2.0, None),
    (INF, 0.5, 1.51633),
    (INF, 7.503, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9720209B2/example-1")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[15:-1])
print(json.dumps(out))
