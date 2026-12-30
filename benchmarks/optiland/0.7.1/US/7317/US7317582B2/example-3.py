"""Zoom projection lens, 19 elements, 96.39 to 154.3 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d39, d41
    1: (6.9, 34.15, 11.0, 13.63262),
    2: (24.7, 2.33, 25.03, 13.53841),
}


def rows(d8, d20, d39, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (-168.281, 3.0, 1.58913),  # 1
        (-250.323, 1.2, None),
        (182.115, 8.5, 1.497),
        (-182.115, 1.0, None),
        (76.767, 8.9, 1.7725),  # 5
        (1495.473, 2.0, None),
        (-1659.724, 3.0, 1.8061),
        (88.57, d8, None),
        (86.983, 5.7, 1.7725),
        (-596.427, 1.1, None),  # 10
        (-281.532, 2.6, 1.48749),
        (37.072, 14.3, None),
        (-118.479, 2.0, 1.48749),
        (86.916, 6.5, None),
        (-65.186, 2.8, 1.48749),  # 15
        (607.838, 3.4, None),
        (125.821, 6.2, 1.5927),
        (-134.162, 2.1, None),
        (-96.116, 2.6, 1.58913),
        (-1236.869, d20, None),  # 20
        (INF, 3.0, None),
        (-202.574, 10.9, 1.456),
        (-40.888, 0.8, None),
        (-40.269, 2.3, 1.58913),
        (-92.13, 5.1, None),  # 25
        (129.693, 10.0, 1.4565),
        (-129.693, 0.5, None),
        (129.693, 10.0, 1.4565),
        (-129.693, 4.0, None),
        (-101.932, 3.0, 1.58913),  # 30
        (-674.891, 27.0, None),
        (178.904, 4.0, 1.7725),
        (85.847, 5.0, None),
        (927.613, 11.5, 1.497),
        (-59.13, 5.5, None),  # 35
        (-55.922, 3.0, 1.834),
        (-82.04, 0.3, None),
        (91.98, 8.9, 1.497),
        (INF, d39, None),
        (INF, 93.5, 1.5168),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-3")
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
