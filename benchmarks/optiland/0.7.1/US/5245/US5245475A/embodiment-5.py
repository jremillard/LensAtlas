"""Zoom camera adapter for an endoscope with its eyepiece lenses in front, 12 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.097  # no value depends on it

POSITIONS = {  # d12, d15, d20, d22
    1: (2.268, 3.325, 0.959, 6.219548),
    2: (3.403, 0.553, 2.597, 6.027111),
}


def rows(d12, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-26.8153, 0.4418, 1.51823),  # 1
        (-1.4579, 0.1369, None),
        (2.519, 0.486, 1.6223),
        (-2.519, 0.243, None),
        (-3.1901, 0.3932, 1.74),  # 5
        (1.062, 0.804, 1.53256),
        (-4.2432, 1.047, None),
        (-8.2833, 0.6538, 1.53256),
        (-2.4748, 2.0984, None),
        (6.0567, 0.6052, 1.72),  # 10
        (-6.0567, 0.4418, 1.78472),
        (INF, d12, None),
        (-3.0094, 0.6627, 1.84666),
        (-1.6368, 0.3534, 1.62374),
        (3.8518, d15, None),  # 15
        (8.3623, 1.2193, 1.62041),
        (-5.9383, 0.0884, None),
        (4.063, 2.0808, 1.51633),
        (-4.063, 0.3534, 1.85026),
        (10.1966, d20, None),  # 20
        (INF, 0.4418, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5245475A/embodiment-5")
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
out["f_rear_1"] = focal_length(build(table[9:22]))
table = rows(*POSITIONS[2])
out["f_rear_2"] = focal_length(build(table[9:22]))
print(json.dumps(out))
