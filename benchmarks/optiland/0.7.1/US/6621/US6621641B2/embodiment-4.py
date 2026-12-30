"""Camera lens, 9 elements, 16.67 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius, thickness, index
    (47.23, 4.99, 1.80393),  # 1
    (844.76, 1.1, None),
    (22.27, 1.74, 1.45262),
    (14.03, 8.63, None),
    (-35.15, 2.66, 1.55339),  # 5
    (14.72, 21.52, None),
    (INF, 10.14, None),
    (107.85, 6.99, 1.53553),
    (-30.71, 0.68, None),
    (-81.02, 3.1, 1.83957),  # 10
    (34.57, 8.43, 1.497),
    (-40.02, 0.33, None),
    (119.54, 8.59, 1.603),
    (-27.04, 2.75, 1.84472),
    (-60.74, 0.23, None),  # 15
    (36.26, 6.88, 1.43425),
    (-80.64, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.51633),
    (INF, 6.931044, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621641B2/embodiment-4")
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
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
