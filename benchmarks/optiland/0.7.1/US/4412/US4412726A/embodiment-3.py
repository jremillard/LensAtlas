"""Fisheye lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.1421, 0.1299, 1.713),  # 1
    (0.7439, 0.5688, None),
    (1.4389, 0.0938, 1.618),
    (0.7998, 0.3313, None),
    (7.0679, 0.125, 1.805),  # 5
    (INF, 0.0063, None),
    (1.5149, 0.3588, 1.59551),
    (-0.7304, 0.0969, 1.6228),
    (4.403, 0.0806, None),
    (INF, 0.0938, 1.581),  # 10
    (INF, 0.1875, None),
    (-3.5894, 0.05, 1.58144),
    (1.2959, 0.25, 1.63854),
    (-1.0011, 0.0063, None),
    (3.1647, 0.2919, 1.48749),  # 15
    (-0.7778, 0.0913, 1.80518),
    (-1.9458, 2.21286, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4412726A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
