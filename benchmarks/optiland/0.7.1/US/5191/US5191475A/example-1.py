"""Zoom lens, 19 elements, 10.4 to 99.8 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d7, d12, d15, d33
    1: (1.49, 62.69, 2.15, 3.934319),
    2: (58.21, 6.69, 1.43, 3.938116),
}


def rows(d7, d12, d15, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-696.661, 5.29, 1.81265),  # 1
        (172.951, 15.58, 1.60548),
        (-193.102, 0.23, None),
        (154.848, 8.76, 1.60548),
        (INF, 0.23, None),  # 5
        (66.583, 9.89, 1.60548),
        (141.636, d7, None),
        (87.651, 2.02, 1.71615),
        (22.618, 8.99, None),
        (-34.228, 2.02, 1.71615),  # 10
        (25.905, 7.01, 1.81265),
        (283.385, d12, None),
        (-33.968, 1.55, 1.76651),
        (43.779, 3.83, 1.81265),
        (INF, d15, None),  # 15
        (INF, 2.0, None),
        (-178.924, 4.38, 1.64419),
        (-39.192, 0.16, None),
        (185.209, 10.24, 1.57124),
        (-16.159, 1.5, 1.62984),  # 20
        (-64.575, 37.0, None),
        (-205.182, 6.21, 1.51313),
        (-31.105, 0.2, None),
        (-46.083, 1.5, 1.83932),
        (42.521, 8.57, 1.48915),  # 25
        (-37.693, 0.2, None),
        (58.676, 7.61, 1.51313),
        (-39.86, 1.5, 1.83932),
        (-68.508, 1.5, None),
        (27.201, 4.49, 1.52032),  # 30
        (40.006, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191475A/example-1")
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
