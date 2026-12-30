"""Zoom lens, 20 elements, 10.4 to 99.8 mm, f/1.7. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d15, d35
    1: (1.49, 62.69, 2.15, 3.9803),
    2: (58.21, 6.69, 1.43, 3.9841),
}


def rows(d7, d12, d15, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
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
        (-203.987, 4.74, 1.64419),
        (-35.909, 0.16, None),
        (104.123, 8.71, 1.57124),
        (-17.794, 1.5, 1.62984),  # 20
        (-124.948, 38.0, None),
        (-48.696, 5.11, 1.63004),
        (-26.81, 0.15, None),
        (-43.311, 1.5, 1.83932),
        (27.644, 9.54, 1.50014),  # 25
        (-37.619, 0.15, None),
        (35.596, 7.05, 1.60718),
        (-128.115, 0.15, None),
        (49.259, 4.83, 1.5344),
        (-677.709, 1.5, 1.83932),  # 30
        (24.553, 2.0, None),
        (24.835, 6.16, 1.6226),
        (-938.344, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5191475A/example-3")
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
