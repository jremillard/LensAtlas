"""US3868175A/lens-1: microscope objective, 5 elements, 4.583 mm, NA 0.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.04956

ROWS = [  # radius, thickness, index
    (15.5, 3.0, 1.50129),  # 1
    (-6.29, 1.5, 1.78161),
    (-42.231, 5.569, None),
    (8.21, 3.0, 1.69669),
    (-5.889, 1.5, 1.78446),  # 5
    (-19.96, 0.214, None),
    (3.026, 3.5, 1.69669),
    (2.821, 0.65566, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3868175A/lens-1")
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
