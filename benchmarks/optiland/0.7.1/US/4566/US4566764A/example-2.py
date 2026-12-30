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
    (345.741, 13.165, 1.60311),  # 1
    (1817.143, 0.816, None),
    (144.478, 6.531, 1.64769),
    (57.009, 26.353, None),
    (323.662, 11.226, 1.48749),  # 5
    (67.288, 34.175, None),
    (144.572, 14.287, 1.80518),
    (-2624.306, 18.524, None),
    (393.758, 38.906, 1.8061),
    (-119.088, 0.816, None),  # 10
    (-201.635, 31.35, 1.48749),
    (-66.128, 6.123, 1.80518),
    (174.399, 8.021, None),
    (-343.982, 12.413, 1.691),
    (-100.274, 0.816, None),  # 15
    (711.868, 13.879, 1.691),
    (-152.136, 148.989421, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4566764A/example-2")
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
