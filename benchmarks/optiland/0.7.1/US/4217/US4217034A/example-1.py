"""Camera lens, 8 elements, 100 mm, f/2.5. Optiland 0.7.1.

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
    (276.34, 13.26, 1.51633),  # 1
    (1748.71, 0.41, None),
    (93.95, 7.19, 1.51112),
    (42.38, 22.69, None),
    (201.92, 4.9, 1.51454),  # 5
    (42.0, 14.98, None),
    (116.47, 34.93, 1.74077),
    (-208.58, 11.87, None),
    (-1869.36, 16.04, 1.58913),
    (-66.96, 0.57, None),  # 10
    (-118.34, 10.88, 1.80518),
    (139.95, 9.64, None),
    (-360.8, 14.03, 1.51633),
    (-66.6, 0.41, None),
    (402.67, 13.08, 1.51633),  # 15
    (-157.14, 156.241, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4217034A/example-1")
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
