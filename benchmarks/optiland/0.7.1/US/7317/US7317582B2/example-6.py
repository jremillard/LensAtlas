"""Zoom projection lens, 17 elements, 28.93 to 38.53 mm, f/2.4. Optiland 0.7.1.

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
    1: (48.7, 11.0, 3.3, 15.5, 4.671584),
    2: (6.1, 9.4, 4.95, 23.4, 3.622162),
}


def rows(d12, d19, d27, d35, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (100.25, 3.4, 1.78472),  # 1
        (62.092, 8.7, None),
        (102.718, 13.7, 1.58913),
        (-412.312, 0.8, None),
        (90.301, 2.6, 1.497),  # 5
        (37.482, 15.6, None),
        (-153.337, 2.1, 1.497),
        (58.722, 7.3, None),
        (337.645, 2.1, 1.497),
        (76.109, 0.9, None),  # 10
        (57.062, 7.3, 1.71736),
        (187.32, d12, None),
        (58.649, 2.7, 1.883),
        (35.295, 23.7, None),
        (INF, 1.0, None),  # 15
        (216.102, 4.5, 1.71736),
        (-84.45, 15.8, None),
        (-53.73, 10.2, 1.56883),
        (-39.951, d19, None),
        (-44.802, 2.7, 1.835),  # 20
        (-477.367, 4.1, None),
        (-144.976, 9.0, 1.497),
        (-55.671, 0.5, None),
        (789.245, 5.9, 1.497),
        (-90.97, 0.3, None),  # 25
        (72.267, 11.3, 1.4565),
        (-217.365, d27, None),
        (752.473, 2.8, 1.834),
        (60.655, 4.7, None),
        (287.456, 7.8, 1.497),  # 30
        (-85.523, 4.9, None),
        (-45.608, 2.6, 1.834),
        (-55.469, 0.7, None),
        (166.87, 10.4, 1.4565),
        (-72.557, d35, None),  # 35
        (INF, 91.5, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-6")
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
