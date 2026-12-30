"""Zoom lens, 7 elements, 39.135 to 101.761 mm, f/4.6 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.41, 7.700808),
    2: (7.82, 32.251038),
    3: (2.5, 71.787249),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (21.276, 2.04, 1.8061),  # 1
        (40.701, 2.57, None),
        (-15.416, 1.5, 1.883),
        (22.883, 5.0, 1.56883),
        (-13.978, 1.02, None),  # 5
        (33.098, 3.37, 1.48749),
        (-25.635, 0.5, None),
        (INF, d8, None),
        (-59.982, 3.27, 1.834),
        (-18.865, 1.6, None),  # 10
        (-17.23, 1.5, 1.835),
        (-227.038, 3.59, None),
        (-16.063, 1.5, 1.48749),
        (-51.106, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-10")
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
