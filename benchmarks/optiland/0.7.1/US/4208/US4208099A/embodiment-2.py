"""US4208099A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.2113, 0.3427, 1.6134),  # 1
    (-2.1142, 0.9361, 1.74077),
    (-1.9044, 4.0669, None),
    (4.0145, 0.6391, 1.497),
    (-2.2709, 0.2458, 1.80518),  # 5
    (-61.0911, 0.0344, None),
    (2.9691, 0.9712, 1.497),
    (-1.8277, 0.3532, 1.52682),
    (80.9474, 0.0246, None),
    (1.859, 0.7707, 1.497),  # 10
    (22.5264, 0.0246, None),
    (1.0741, 1.1615, 1.78472),
    (0.6378, 0.1654, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4208099A/embodiment-2")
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
