"""Camera lens, 9 elements, 100 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d16
    1: (12.192, 1.472, 11.72571),
    2: (13.067, 0.597, 11.72571),
}


def rows(d6, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.409, 1.813, 1.50032),  # 1
        (-52.905, 0.038, None),
        (21.406, 1.763, 1.50032),
        (-59.375, 0.388, None),
        (-45.0, 0.625, 1.7495),  # 5
        (55.968, d6, None),
        (-21.434, 0.813, 1.69895),
        (-8.861, 0.288, 1.5168),
        (60.284, 0.5, None),
        (-48.75, 0.375, 1.6968),  # 10
        (13.432, d11, None),
        (-20.75, 0.5, 1.51454),
        (-10.399, 28.067, None),
        (-19.068, 0.5, 1.5168),
        (-28.75, 0.375, 1.51118),  # 15
        (-18.584, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4113357A/example-4")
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
lens = build(table)
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:16]))
print(json.dumps(out))
