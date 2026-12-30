"""Projection zoom lens, 14 elements, 1 to 1.945 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.1125, 0.1318, 0.8351, 0.1063, -0.0002338679),
    2: (0.4509, 0.1296, 0.4529, 0.1522, -0.000130253),
    3: (0.8811, 0.1577, 0.0444, 0.1024, -5.04153e-05),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (2.1105, 0.048, 1.8061),  # 1
        (1.031, 0.192, 1.48749),
        (5.3884, 0.0047, None),
        (1.0437, 0.1707, 1.48749),
        (3.9438, d5, None),  # 5
        (3.3063, 0.0387, 1.713),
        (0.8851, 0.0896, None),
        (-1.7294, 0.0387, 1.56732),
        (0.8397, d9, None),
        (1.2683, 0.0747, 1.80518),  # 10
        (11.6863, d11, None),
        (1.1066, 0.0372, 1.69895),
        (0.7308, 0.1374, 1.48749),
        (-1.1791, 0.0047, None),
        (1.2652, 0.0572, 1.48749),  # 15
        (9.4136, d16, None),
        (-1.3734, 0.0387, 1.7432),
        (-5.1033, 0.0142, None),
        (0.5858, 0.0697, 1.713),
        (1.1146, 0.1195, None),  # 20
        (0.6654, 0.1178, 1.69895),
        (0.3994, 0.0865, None),
        (1.8913, 0.0387, 1.64769),
        (0.3963, 0.0647, None),
        (0.5123, 0.0697, 1.60311),  # 25
        (-4.2626, 0.6789, None),
        (INF, 0.0465, 1.50847),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069157B2/example-3")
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
