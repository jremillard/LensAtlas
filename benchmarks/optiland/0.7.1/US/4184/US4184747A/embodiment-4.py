"""US4184747A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.2908, 0.252, 1.62041),  # 1
    (4.5524, 1.0526, 1.72),
    (-2.1927, 4.4228, None),
    (4.0719, 0.733, 1.4925),
    (-2.3197, 0.2302, 1.80741),  # 5
    (-18.3419, 0.0383, None),
    (2.3008, 0.8866, 1.4925),
    (-1.9633, 0.2086, 1.57501),
    (13.582, 0.0007, None),
    (1.5303, 0.3884, 1.4925),  # 10
    (11.9453, 0.0053, None),
    (1.1004, 1.1216, 1.804),
    (0.6123, 0.1793, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
