"""US4624535A/embodiment-3: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (-0.728, 0.627, 1.6134),  # 1
    (-5.436, 0.435, 1.5927),
    (-1.295, 1.0, None),
    (-14.944, 0.51, 1.497),
    (-1.708, 0.071, None),  # 5
    (3.062, 0.522, 1.497),
    (-1.303, 0.327, 1.80518),
    (14.741, 0.36, None),
    (1.407, 0.397, 1.5927),
    (-21.561, 0.144, None),  # 10
    (1.062, 0.677, 1.863),
    (0.611, 0.522, None),
    (INF, 0.022, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4624535A/embodiment-3")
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
