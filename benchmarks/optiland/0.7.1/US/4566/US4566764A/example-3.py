"""Photographic lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (301.607, 13.76, 1.691),  # 1
    (1212.076, 0.816, None),
    (182.18, 6.531, 1.64769),
    (61.267, 23.251, None),
    (227.384, 15.528, 1.497),  # 5
    (63.042, 38.787, None),
    (142.748, 18.965, 1.80518),
    (-2384.811, 19.524, None),
    (442.244, 35.571, 1.8061),
    (-116.353, 0.816, None),  # 10
    (-199.132, 26.982, 1.48749),
    (-64.941, 6.123, 1.80518),
    (175.424, 8.046, None),
    (-370.617, 12.193, 1.691),
    (-99.491, 0.816, None),  # 15
    (653.557, 15.785, 1.691),
    (-171.02, 149.4885, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4566764A/example-3")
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
