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
    (213.988, 13.866, 1.58913),  # 1
    (757.984, 0.407, None),
    (115.437, 6.514, 1.69895),
    (47.643, 21.658, None),
    (414.827, 11.195, 1.48749),  # 5
    (68.735, 18.197, None),
    (145.876, 42.746, 1.80518),
    (-260.739, 12.091, None),
    (-149.613, 38.675, 1.7495),
    (-93.185, 0.814, None),  # 10
    (676.625, 31.795, 1.62041),
    (-79.535, 6.107, 1.80518),
    (180.516, 5.822, None),
    (-33892.296, 13.434, 1.691),
    (-114.652, 0.814, None),  # 15
    (762.03, 12.213, 1.691),
    (-370.144, 149.090509, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4566764A/example-4")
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
