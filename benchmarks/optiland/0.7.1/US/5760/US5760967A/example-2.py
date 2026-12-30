"""Zoom lens, 22 elements, 9.5 to 133 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d20, d41
    1: (2.6, 50.76, 4.0, 10.017196),
    2: (34.38, 14.61, 8.37, 10.024726),
    3: (53.98, 2.21, 1.17, 10.002863),
}


def rows(d10, d17, d20, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-232.61, 2.5, 1.81264),  # 1
        (234.08, 8.73, None),
        (-553.0, 8.31, 1.43496),
        (-126.13, 12.02, None),
        (244.28, 12.39, 1.49845),  # 5
        (-147.31, 0.15, None),
        (86.2, 11.67, 1.49845),
        (2257.02, 0.5, None),
        (56.58, 6.28, 1.69979),
        (78.22, d10, None),  # 10
        (80.39, 1.0, 1.82017),
        (18.69, 4.14, None),
        (-238.72, 0.8, 1.80811),
        (145.49, 3.87, None),
        (-20.4, 0.8, 1.77621),  # 15
        (31.76, 4.59, 1.85501),
        (-47.21, d17, None),
        (-28.33, 0.9, 1.77621),
        (35.47, 4.05, 1.81265),
        (-443.14, d20, None),  # 20
        (INF, 1.83, None),
        (255.0, 5.26, 1.67),
        (-32.99, 0.1, None),
        (74.08, 6.99, 1.51678),
        (-25.63, 1.4, 1.82017),  # 25
        (-321.97, 0.1, None),
        (50.07, 7.25, 1.58482),
        (-29.92, 1.5, 1.82017),
        (133.07, 14.6, None),
        (296.81, 6.78, 1.51825),  # 30
        (-34.6, 0.15, None),
        (-198.34, 1.5, 1.83932),
        (32.91, 6.67, 1.48915),
        (-107.26, 0.15, None),
        (72.63, 8.42, 1.51825),  # 35
        (-26.85, 1.4, 1.83932),
        (-101.49, 0.15, None),
        (69.95, 6.28, 1.48915),
        (-56.3, 3.4, None),
        (INF, 55.5, 1.51825),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760967A/example-2")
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
