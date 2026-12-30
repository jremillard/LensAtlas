"""Endoscope objective with two magnifications, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (1.747, 0.273, -0.06947339),
    2: (0.36, 1.66, -0.06493092),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2883, 1.883),  # 1
        (1.081, 0.5621, None),
        (INF, 2.7024, 1.8061),
        (INF, 0.3963, None),
        (-1.4938, 0.1802, 1.69895),  # 5
        (INF, 0.7206, 1.51633),
        (-1.3784, d7, None),
        (3.4951, 1.8016, 1.755),
        (-3.1732, 0.5765, None),
        (-1.8835, 0.2883, 1.7552),  # 10
        (-4.5297, 0.1802, None),
        (9.1589, 0.8648, 1.72916),
        (28.4186, 0.0721, None),
        (INF, d14, None),
        (INF, 0.4468, 1.514),  # 15
        (INF, 1.8662, None),
        (INF, 0.5765, 1.51633),
        (INF, 0.5765, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-4")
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
print(json.dumps(out))
