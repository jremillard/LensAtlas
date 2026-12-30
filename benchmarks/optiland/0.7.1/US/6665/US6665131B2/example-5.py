"""Scanner lens, 7 elements, 46.365 mm, magnification -1.254. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 60.49928  # of the object

ROWS = [  # radius, thickness, index
    (32.82211, 3.3, 1.59527),  # 1
    (-158.35126, 1.9, None),
    (16.73286, 6.1, 1.59527),
    (-89.93069, 1.5, 1.65803),
    (7.761, 2.8, 1.65532),  # 5
    (11.97939, 1.5, None),
    (INF, 8.5, None),
    (-9.62378, 1.3, 1.65803),
    (113.72428, 5.2, 1.59527),
    (-15.2235, 0.1, None),  # 10
    (-645.19078, 3.4, 1.72056),
    (-24.60538, 73.41677, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665131B2/example-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
