"""US4208099A/embodiment-5: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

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
    (-1.183, 0.2986, 1.6134),  # 1
    (80.2098, 0.9124, 1.7495),
    (-1.934, 4.0024, None),
    (4.3063, 0.6292, 1.497),
    (-1.6468, 0.242, 1.7847),  # 5
    (15.9252, 0.0339, None),
    (2.7742, 0.9526, 1.497),
    (-1.4761, 0.3555, 1.5213),
    (-3.4827, 0.0242, None),
    (1.7216, 0.5324, 1.497),  # 10
    (3.4741, 0.0242, None),
    (0.9712, 1.1268, 1.78472),
    (0.5879, 0.1629, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4208099A/embodiment-5")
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
