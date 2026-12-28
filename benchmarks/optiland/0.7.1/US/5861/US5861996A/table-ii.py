"""US5861996A/table-ii: microscope objective, 10 elements, 3.33 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.661

ROWS = [  # radius, thickness, index
    (-12.59, 1.5, 1.60311),  # 1
    (5.76, 3.13, 1.60342),
    (-22.02, 20.0, None),
    (-11.41, 3.0, 1.552),
    (10.24, 5.5, 1.43388),  # 5
    (-14.03, 0.13, None),
    (29.48, 6.5, 1.43388),
    (-8.65, 1.5, 1.57501),
    (-40.18, 1.88, None),
    (13.67, 7.0, 1.44488),  # 10
    (-11.5, 2.0, 1.60342),
    (-21.25, 0.25, None),
    (8.7, 3.63, 1.47982),
    (25.78, 0.25, None),
    (3.92, 4.75, 1.60311),  # 15
    (2.39, 0.85, None),
    (INF, 0.17, 1.522),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5861996A/table-ii")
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
