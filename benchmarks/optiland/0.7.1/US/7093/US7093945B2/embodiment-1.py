"""Endoscope camera objective with laser and infrared filters. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.042  # no value depends on it
DISTANCE = 10.4  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.36, 1.883),  # 1
    (0.8, 0.52, None),
    (INF, 0.03, None),
    (INF, 0.4, 1.523),
    (INF, 0.2, None),  # 5
    (6.3219, 1.7181, 1.713),
    (-1.8032, 0.07, None),
    (INF, 0.03, None),
    (INF, 0.3, 1.523),
    (INF, 0.03, None),  # 10
    (INF, 0.3, 1.523),
    (INF, 0.03, None),
    (INF, 0.3, 1.523),
    (INF, 0.03, None),
    (INF, 0.15, None),  # 15
    (2.1798, 1.2, 1.6968),
    (-1.3, 0.26, 1.84666),
    (-6.6799, 0.1, None),
    (INF, 0.03, None),
    (INF, 0.3, 1.523),  # 20
    (INF, 0.509, None),
    (INF, 0.03, None),
    (INF, 0.98, 1.53172),
    (INF, 0.0, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7093945B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
