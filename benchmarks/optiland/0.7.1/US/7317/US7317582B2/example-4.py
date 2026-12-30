"""Zoom projection lens, 17 elements, 27.84 to 37.84 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d27, d35, d37
    1: (46.8, 10.6, 3.17, 14.41, 4.893741),
    2: (5.9, 9.18, 4.61, 21.98, 4.910273),
}


def rows(d12, d19, d27, d35, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (95.0, 3.3, 1.78472),  # 1
        (59.51, 8.4, None),
        (102.25, 13.2, 1.58913),
        (-487.0, 0.8, None),
        (66.87, 2.5, 1.497),  # 5
        (33.58, 15.0, None),
        (-221.56, 2.0, 1.497),
        (45.2, 7.0, None),
        (260.0, 2.0, 1.497),
        (65.24, 0.9, None),  # 10
        (46.3, 7.0, 1.71736),
        (123.0, d12, None),
        (67.7, 2.6, 1.883),
        (35.65, 22.8, None),
        (INF, 1.0, None),  # 15
        (131.5, 4.3, 1.71736),
        (-90.8, 15.2, None),
        (-54.2, 9.8, 1.56883),
        (-41.54, d19, None),
        (-48.75, 2.6, 1.835),  # 20
        (133.5, 0.5, None),
        (169.0, 8.6, 1.497),
        (-62.14, 0.5, None),
        (-6982.0, 5.7, 1.497),
        (-81.8, 0.3, None),  # 25
        (70.6, 10.9, 1.4565),
        (-120.0, d27, None),
        (380.0, 2.7, 1.834),
        (60.1, 4.5, None),
        (257.0, 7.5, 1.497),  # 30
        (-102.0, 4.7, None),
        (-46.3, 2.5, 1.834),
        (-50.9, 0.7, None),
        (168.29, 10.0, 1.4565),
        (-93.8, d35, None),  # 35
        (INF, 88.0, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-4")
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
print(json.dumps(out))
