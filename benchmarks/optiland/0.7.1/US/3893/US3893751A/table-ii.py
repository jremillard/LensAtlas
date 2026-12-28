"""US3893751A/table-ii: microscope objective, 5 elements, 4.57 mm, NA 0.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.0324

ROWS = [  # radius, thickness, index
    (14.689, 3.0, 1.52241),  # 1
    (-5.967, 1.5, 1.80784),
    (-52.497, 4.965, None),
    (7.338, 3.0, 1.69669),
    (-5.821, 1.5, 1.80491),  # 5
    (-18.867, 0.214, None),
    (3.343, 3.5, 1.78833),
    (2.614, 0.66538, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3893751A/table-ii")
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
