"""US4418988A/table-ii: microscope objective, 5 elements, 4.56 mm, NA 0.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.0192

ROWS = [  # radius, thickness, index
    (8.194, 3.175, 1.497),  # 1
    (-6.319, 1.0, 1.757),
    (100.16, 0.062, None),
    (5.65, 1.5, 1.62),
    (10.03, 2.86, None),  # 5
    (4.09, 1.5, 1.786),
    (8.127, 0.053, None),
    (2.715, 2.25, 1.786),
    (2.157, 0.42184, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4418988A/table-ii")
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
