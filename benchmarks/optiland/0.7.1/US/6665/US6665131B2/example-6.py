"""Scanner lens, 7 elements, 46.584 mm, magnification -1.254. Optiland 0.7.1.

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
DISTANCE = 60.80327  # of the object

ROWS = [  # radius, thickness, index
    (30.82309, 3.6, 1.59527),  # 1
    (-182.77199, 1.2, None),
    (17.10931, 6.3, 1.5899),
    (-99.91051, 1.5, 1.65803),
    (7.8, 2.9, 1.65532),  # 5
    (12.11317, 1.5, None),
    (INF, 8.5, None),
    (-9.57508, 1.3, 1.65803),
    (113.82233, 5.2, 1.5899),
    (-15.14809, 0.1, None),  # 10
    (-601.07281, 3.5, 1.72056),
    (-24.82086, 75.16351, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665131B2/example-6")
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
