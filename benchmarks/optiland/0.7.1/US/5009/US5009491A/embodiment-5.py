"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.43 to 2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (29.369, 1.8, 0.3966796),
    2: (14.887, 10.015, 0.3967062),
    3: (2.4, 30.358, 0.396442),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-80.935, 1.3, 1.6935),  # 1
        (13.284, 3.2, 1.80518),
        (27.117, d3, None),
        (-246.316, 1.0, 1.80518),
        (21.404, 3.5, 1.6935),  # 5
        (-46.664, 0.1, None),
        (31.748, 2.7, 1.6935),
        (-61.913, d8, None),
        (INF, 1.4, None),
        (8.2, 3.2, 1.805),  # 10
        (16.211, 1.0, None),
        (66.876, 1.8, 1.7569),
        (6.077, 2.2, None),
        (-24.816, 1.7, 1.6935),
        (-13.364, 0.1, None),  # 15
        (18.135, 2.2, 1.6935),
        (-125.171, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
