"""Wide-angle lens, 11 elements, 100 mm, f/3.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (190.75, 24.59, 1.6779),  # 1
    (338.6, 0.55, None),
    (116.61, 8.2, 1.7859),
    (58.66, 35.08, None),
    (109.84, 8.2, 1.7859),  # 5
    (58.41, 10.93, None),
    (107.9, 5.46, 1.7859),
    (61.18, 10.93, None),
    (203.49, 20.55, 1.59551),
    (-390.66, 0.82, None),  # 10
    (204.5, 5.46, 1.6968),
    (48.75, 39.12, 1.5927),
    (-73.14, 8.74, None),
    (-131.43, 39.34, 1.8074),
    (-70.21, 5.46, 1.84666),  # 15
    (326.17, 4.37, None),
    (-364.77, 14.59, 1.618),
    (-78.24, 0.82, None),
    (-485.85, 15.57, 1.618),
    (-116.31, 203.282878, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976366A/embodiment-1")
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
out["bf"] = focus(lens)
print(json.dumps(out))
