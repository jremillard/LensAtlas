"""Zoom projection lens, 15 elements, 55.83 to 92.72 mm, f/2.4. Optiland 0.7.1.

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

POSITIONS = {  # d4, d14, d31, d33
    1: (3.6, 28.32, 10.0, 9.732757),
    2: (24.6284, 7.2592, 20.9021, 9.261304),
}


def rows(d4, d14, d31, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (85.995, 2.9, 1.78472),  # 1
        (53.333, 2.6, None),
        (55.903, 10.7, 1.6968),
        (24386.946, d4, None),
        (201.376, 5.2, 1.7725),  # 5
        (-4186.792, 1.0, None),
        (95.797, 2.2, 1.497),
        (29.92, 14.4, None),
        (-77.957, 2.5, 1.7725),
        (87.234, 1.7, None),  # 10
        (58.021, 5.9, 1.84666),
        (-343.528, 1.7, None),
        (-55.209, 2.4, 1.835),
        (916.12, d14, None),
        (INF, 18.2, None),  # 15
        (-29.443, 11.2, 1.5168),
        (-37.176, 1.5, None),
        (62.585, 12.8, 1.497),
        (-77.869, 0.6, None),
        (73.217, 8.2, 1.497),  # 20
        (-228.864, 3.4, None),
        (-75.455, 3.0, 1.8042),
        (553.971, 16.5, None),
        (106.906, 3.5, 1.7725),
        (47.664, 4.1, None),  # 25
        (144.895, 10.5, 1.4565),
        (-68.374, 2.5, None),
        (-51.129, 3.5, 1.834),
        (-72.664, 0.3, None),
        (66.746, 12.2, 1.4565),  # 30
        (-139.985, d31, None),
        (INF, 88.0, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-2")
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
