"""Camera lens, 10 elements, 8.24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.125  # of the object

ROWS = [  # radius, thickness, index
    (61.901, 1.5, 1.7725),  # 1
    (13.205, 4.26, None),
    (121.803, 4.8, 1.84666),
    (-36.864, 2.73, None),
    (38.333, 1.75, 1.816),  # 5
    (9.763, 5.68, None),
    (19.658, 1.0, 1.84666),
    (10.795, 6.3, 1.72),
    (-15.071, 8.17, None),
    (-7.664, 1.0, 1.6727),  # 10
    (-179.325, 6.49, 1.7725),
    (-12.053, 0.1, None),
    (192.826, 1.0, 1.84666),
    (17.71, 1.08, None),
    (77.386, 3.35, 1.618),  # 15
    (-21.137, 0.1, None),
    (16.978, 5.08, 1.7725),
    (-132.89, 1.5, None),
    (INF, 0.75, 1.51633),
    (INF, 9.807701, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7209300B2/embodiment-5")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
