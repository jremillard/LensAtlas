"""Tele extender behind the lens, 11 elements, 1.98 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius, thickness, index
    (74.075, 1.6, 1.883),  # 1
    (25.274, 2.62, None),
    (34.423, 5.2, 1.62588),
    (-66.863, 1.5, 1.713),
    (-99.511, 7.29, None),  # 5
    (-1362.683, 1.2, 1.72916),
    (19.314, 7.0, 1.64769),
    (-30.435, 0.52, None),
    (-32.0, 1.2, 1.883),
    (49.412, 2.62, None),  # 10
    (40.183, 4.6, 1.6134),
    (-52.456, 2.0, 1.94595),
    (-626.881, 4.16, None),
    (-43.713, 1.5, 1.83481),
    (74.821, 8.46, 1.65412),  # 15
    (-24.999, 0.95, None),
    (-71.68, 1.55, 1.84666),
    (-104.939, 52.91695, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-5")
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
out["m"] = magnification(lens)
print(json.dumps(out))
