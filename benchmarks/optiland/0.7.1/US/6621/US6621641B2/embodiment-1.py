"""Camera lens, 9 elements, 15.71 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.79  # no value depends on it

ROWS = [  # radius, thickness, index
    (48.79, 5.14, 1.83356),  # 1
    (824.74, 0.83, None),
    (22.6, 2.04, 1.49506),
    (14.78, 8.29, None),
    (-44.7, 1.91, 1.64664),  # 5
    (18.09, 33.03, None),
    (INF, 19.52, None),
    (69.68, 6.35, 1.57111),
    (-50.52, 0.45, None),
    (-12266.88, 2.1, 1.84481),  # 10
    (31.44, 8.25, 1.497),
    (-71.0, 0.27, None),
    (106.73, 8.27, 1.603),
    (-26.88, 2.07, 1.83741),
    (-108.56, 0.29, None),  # 15
    (40.03, 7.07, 1.43425),
    (-70.23, 0.0, None),
    (INF, 33.0, 1.60859),
    (INF, 13.2, 1.51633),
    (INF, 8.572649, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6621641B2/embodiment-1")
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
