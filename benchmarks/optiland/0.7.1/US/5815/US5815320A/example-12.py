"""Zoom lens, 10 elements, 39.07 to 111.86 mm, f/3.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12, d18
    1: (2.5, 3.76, 13.82, 6.156554),
    2: (22.34, 1.57, 0.99, 48.365198),
}


def rows(d3, d9, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.24, 1.3, 1.84666),  # 1
        (22.42, 2.8, 1.48749),
        (263.66, d3, None),
        (INF, 2.75, None),
        (-15.71, 0.8, 1.7432),  # 5
        (17.56, 2.2, 1.48749),
        (-38.95, 1.26, None),
        (93.44, 2.36, 1.84666),
        (-25.24, d9, None),
        (188.68, 1.1, 1.84666),  # 10
        (14.87, 4.5, 1.713),
        (-24.97, d12, None),
        (-32.62, 2.8, 1.84666),
        (-19.22, 0.15, None),
        (-26.53, 1.4, 1.6935),  # 15
        (226.61, 5.56, None),
        (-16.01, 1.7, 1.7432),
        (-41.29, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-12")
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
