"""Wide-angle lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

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
    (473.541, 15.96, 1.6223),  # 1
    (155.895, 108.13, None),
    (-639.702, 51.44, 1.80518),
    (-301.437, 52.1, None),
    (543.943, 35.46, 1.618),  # 5
    (114.155, 131.33, None),
    (217.565, 77.41, 1.70154),
    (-191.629, 14.0, 1.71736),
    (-549.137, 14.15, None),
    (841.499, 43.48, 1.6583),  # 10
    (-259.44, 16.96, None),
    (-172.252, 21.32, 1.80518),
    (217.516, 22.13, None),
    (816.84, 37.61, 1.6779),
    (-200.68, 1.23, None),  # 15
    (271.327, 37.2, 1.744),
    (-1152.429, 181.98, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4421390A/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
