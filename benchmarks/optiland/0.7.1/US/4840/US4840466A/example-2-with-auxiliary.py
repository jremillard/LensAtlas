"""Camera lens, 8 elements, 200 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (47.16, 5.0, 1.51633),  # 1
    (30.25, 15.95, None),
    (49.47, 16.67, 1.804),
    (-73.6, 5.36, 1.60717),
    (-641.62, 2.67, None),  # 5
    (-102.27, 4.29, 1.74077),
    (58.87, 3.54, None),
    (-209.65, 16.67, 1.804),
    (-47.63, 4.17, None),
    (INF, 6.25, None),  # 10
    (-221.73, 7.92, 1.68893),
    (-45.2, 4.37, None),
    (-38.74, 3.33, 1.883),
    (144.38, 0.42, None),
    (80.97, 10.42, 1.53256),  # 15
    (-375.56, 126.302916, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4840466A/example-2-with-auxiliary")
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
