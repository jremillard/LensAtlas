"""US4251131A/embodiment-3: microscope objective, 6 elements, 1 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.6

ROWS = [  # radius, thickness, index
    (2.9949, 0.6337, 1.50137),  # 1
    (-1.4548, 0.2076, 1.6134),
    (-260.9195, 1.3446, None),
    (1.1258, 0.6266, 1.497),
    (-1.3402, 0.2066, 1.71736),  # 5
    (3.7298, 0.0339, None),
    (1.007, 0.2236, 1.6935),
    (2.8716, 0.0169, None),
    (0.6238, 0.5522, 1.804),
    (1.0329, 0.12378, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4251131A/embodiment-3")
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
