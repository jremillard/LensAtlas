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
    (240.942, 17.176, 1.48749),  # 1
    (1588.299, 0.407, None),
    (159.816, 6.517, 1.64769),
    (57.344, 21.668, None),
    (263.03, 11.201, 1.48749),  # 5
    (63.681, 37.92, None),
    (121.978, 24.784, 1.80518),
    (-440.173, 17.208, None),
    (-140.681, 10.789, 1.7495),
    (-108.053, 0.815, None),  # 10
    (648.752, 34.213, 1.497),
    (-67.909, 6.11, 1.80518),
    (187.68, 7.596, None),
    (-311.316, 14.256, 1.691),
    (-87.207, 0.815, None),  # 15
    (437.526, 14.256, 1.691),
    (-189.904, 154.283219, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4566764A/example-5")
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
