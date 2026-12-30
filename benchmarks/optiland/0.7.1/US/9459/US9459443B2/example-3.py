"""Endoscope objective, 9 elements, 1 to 0.996 mm, f/3.758 to 3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d11
    1: (0.34913, 3.02798),
    2: (2.58407, 0.79304),
}


def rows(d9, d11):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 0.6034, 1.883),  # 1
        (1.6946, 0.664, None),
        (INF, 0.0151, None),
        (INF, 0.9051, 1.521),
        (INF, 0.3017, None),  # 5
        (-16.6193, 0.6034, 1.883),
        (3.563, 1.1341, None),
        (5.9529, 0.9049, 1.53172),
        (-7.521, d9, None),
        (2.8889, 0.778, 1.497),  # 10
        (2.9891, d11, None),
        (INF, 0.1508, None),
        (21.2097, 0.4532, 1.883),
        (1.3996, 0.8955, 1.80518),
        (6.6235, 0.1438, None),  # 15
        (2.4518, 1.0559, 1.53172),
        (-3.4187, 0.1508, None),
        (3.6407, 0.9051, 1.58144),
        (-1.743, 0.4572, 1.92286),
        (-91.7614, 0.6946, None),  # 20
        (INF, 0.0588, None),
        (INF, 0.0498, 1.53),
        (INF, 5.4425, 1.72916),
        (INF, 0.0151, 1.51),
        (INF, 0.7542, 1.61062),  # 25
        (INF, 0.3017, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-3")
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
print(json.dumps(out))
