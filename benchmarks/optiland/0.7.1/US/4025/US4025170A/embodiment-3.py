"""Zoom lens, 8 elements, 0.99234 to 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d16
    1: (0.30565, 0.15683, 1.280952),
    2: (0.36881, 0.09368, 1.408303),
}


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (3.8596, 0.14035, 1.60311),  # 1
        (INF, 0.03494, None),
        (7.5094, 0.06316, 1.60729),
        (0.6628, d4, None),
        (4.0216, 0.05263, 1.60729),  # 5
        (0.7421, 0.16742, None),
        (1.2428, 0.10526, 1.72342),
        (-30.643, d8, None),
        (1.0579, 0.3614, 1.60311),
        (-1.5508, 0.33634, None),  # 10
        (-0.6291, 0.03509, 1.74077),
        (1.9835, 0.01856, None),
        (-2.8834, 0.09474, 1.6935),
        (-0.6405, 0.00702, None),
        (25.905, 0.09123, 1.6935),  # 15
        (-1.0729, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025170A/embodiment-3")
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
print(json.dumps(out))
