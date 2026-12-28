"""US4251131A/embodiment-1: microscope objective, 6 elements, 1 mm, NA 0.8. Optiland 0.7.1.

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
    (2.7881, 0.6339, 1.5119),  # 1
    (-1.637, 0.2102, 1.67003),
    (INF, 1.3458, None),
    (1.0905, 0.6271, 1.48656),
    (-1.3864, 0.2068, 1.74077),  # 5
    (4.3437, 0.0339, None),
    (1.1285, 0.2244, 1.7865),
    (2.7024, 0.017, None),
    (0.6122, 0.5525, 1.81554),
    (1.0407, 0.12697, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4251131A/embodiment-1")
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
