"""Projection zoom lens, 24 to 31 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (3.8291, 10.2637, 2.213, 1.27, 12.937),
    2: (2.939, 0.4289, 7.2122, 7.0113, 12.695),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (52.926, 6.5, 1.8042),  # 1
        (186.79, 0.2, None),
        (38.235, 1.6, 1.7725),
        (22.221, 7.7, None),
        (494.6, 1.5, 1.60311),  # 5
        (23.641, 10.0, None),
        (-32.693, 1.4, 1.497),
        (-1161.535, d8, None),
        (-100.96, 5.0, 1.835),
        (-43.889, d10, None),  # 10
        (40.324, 8.4, 1.64769),
        (-34.106, 1.0, 1.80518),
        (-100.166, 18.4, None),
        (45.947, 5.0, 1.4565),
        (-25.211, 1.0, 1.58913),  # 15
        (-41.393, d16, None),
        (-1448.769, 2.0, 1.71736),
        (38.272, 6.2, None),
        (-18.444, 1.0, 1.7552),
        (49.387, 8.1, 1.60311),  # 20
        (-26.397, 0.2, None),
        (-267.56, 5.4, 1.7725),
        (-58.014, 0.2, None),
        (77.202, 4.4, 1.60311),
        (INF, d25, None),  # 25
        (51.442, 5.5, 1.78472),
        (10574.205, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-5")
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
