"""Camera lens, 6 elements, 1 mm, f/9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.1818, 0.0335, 1.65844),  # 1
    (0.3033, 0.0076, None),
    (0.294, 0.0231, 1.62004),
    (0.1498, 0.0192, None),
    (0.3135, 0.0115, 1.58913),  # 5
    (0.5115, 0.0915, None),
    (-0.5115, 0.0115, 1.58913),
    (-0.3135, 0.0192, None),
    (-0.1498, 0.0231, 1.62004),
    (-0.294, 0.0076, None),  # 10
    (-0.3033, 0.0335, 1.65844),
    (-0.1818, 0.8530666, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269477A/example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
