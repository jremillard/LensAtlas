"""Copying lens, 6 elements, 99.832 to 100.03 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d10
    1: (1.934, 1.91, 74.78789),
    2: (2.058, 1.786, 82.98776),
    3: (2.554, 1.29, 123.7426),
    4: (2.976, 0.868, 174.2993),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (30.08, 12.647, 1.744),  # 1
        (409.165, 2.48, 1.64831),
        (20.037, d3, None),
        (31.692, 4.464, 1.66446),
        (49.596, 9.175, None),  # 5
        (-91.256, 4.464, 1.62041),
        (-36.403, d7, None),
        (-23.93, 5.704, 1.64831),
        (-136.388, 13.887, 1.717),
        (-33.428, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4319810A/embodiment-3")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_design"] = focal_length(lens)
print(json.dumps(out))
