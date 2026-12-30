"""Camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (365.18, 13.766, 1.60311),  # 1
    (2690.575, 0.814, None),
    (159.523, 6.509, 1.62004),
    (58.779, 26.263, None),
    (229.911, 11.187, 1.48749),  # 5
    (64.315, 41.449, None),
    (148.645, 14.238, 1.80518),
    (-974.563, 24.253, None),
    (467.82, 33.622, 1.8061),
    (-119.192, 0.814, None),  # 10
    (-214.961, 20.108, 1.48749),
    (-69.319, 6.102, 1.80518),
    (156.862, 8.01, None),
    (-585.792, 12.436, 1.691),
    (-105.443, 0.814, None),  # 15
    (820.67, 13.018, 1.691),
    (-182.905, 151.395255, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4566764A/example-1")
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
