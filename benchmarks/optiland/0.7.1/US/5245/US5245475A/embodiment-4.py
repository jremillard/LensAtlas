"""Zoom camera adapter for an endoscope with its eyepiece lenses in front, 9 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d9, d14, d16
    1: (2.268, 3.325, 0.959, 6.402769),
    2: (3.403, 0.553, 2.597, 6.791949),
}


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (9.3736, 0.3976, 1.78472),  # 1
        (3.6115, 1.1486, 1.66672),
        (-8.3036, 3.5165, None),
        (6.0567, 0.6052, 1.72),
        (-6.0567, 0.4418, 1.78472),  # 5
        (INF, d6, None),
        (-3.0094, 0.6627, 1.84666),
        (-1.6368, 0.3534, 1.62374),
        (3.8518, d9, None),
        (8.3623, 1.2193, 1.62041),  # 10
        (-5.9383, 0.0884, None),
        (4.063, 2.0808, 1.51633),
        (-4.063, 0.3534, 1.85026),
        (10.1966, d14, None),
        (INF, 0.4418, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5245475A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_rear_1"] = focal_length(build(table[3:16]))
table = rows(*POSITIONS[2])
out["f_rear_2"] = focal_length(build(table[3:16]))
print(json.dumps(out))
