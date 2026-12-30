"""Camera lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    (371.604, 6.42, 1.58913),  # 1
    (4967.735, 0.22, None),
    (74.335, 3.33, 1.48749),
    (39.447, 17.78, None),
    (147.007, 2.89, 1.48749),  # 5
    (46.904, 20.98, None),
    (131.647, 35.56, 1.72),
    (-1950.662, 8.82, None),
    (264.867, 24.44, 1.72),
    (-89.404, 3.84, None),  # 10
    (-170.222, 13.04, 1.80518),
    (117.564, 6.16, None),
    (-194.538, 5.76, 1.83481),
    (-79.969, 0.22, None),
    (-24683.0, 2.67, 1.80518),  # 15
    (203.211, 10.0, 1.804),
    (-194.169, 136.660103, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4487485A/example-2")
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
