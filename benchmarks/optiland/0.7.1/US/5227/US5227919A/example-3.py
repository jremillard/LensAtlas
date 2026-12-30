"""Zoom lens, 12 elements, 141 to 266.99 mm, f/4.2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d22
    1: (3.48, 28.36, 175.27738),
    2: (31.23, 15.68, 178.251763),
    3: (47.77, 3.0, 178.438095),
}


def rows(d5, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (114.491, 3.2, 1.85501),  # 1
        (73.067, 8.23, 1.60548),
        (-586.907, 0.2, None),
        (124.195, 3.16, 1.60548),
        (153.714, d5, None),  # 5
        (-598.485, 2.2, 1.77621),
        (65.786, 6.26, None),
        (-57.697, 2.2, 1.60548),
        (93.237, 4.6, 1.85501),
        (-389.529, d10, None),  # 10
        (276.232, 4.28, 1.60548),
        (-138.926, 0.2, None),
        (91.269, 4.63, 1.71615),
        (-888.411, 1.69, None),
        (-131.983, 2.5, 1.73429),  # 15
        (-390.509, 20.0, None),
        (-544.918, 2.5, 1.76859),
        (105.061, 2.94, None),
        (3622.722, 4.0, 1.69979),
        (-135.322, 0.2, None),  # 20
        (837.878, 4.14, 1.69979),
        (-157.598, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227919A/example-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
