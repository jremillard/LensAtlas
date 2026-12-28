"""US11067782B2/embodiment-2: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (13.4114, 3.5506, 1.43875),  # 1
    (80.1116, 0.2477, None),
    (9.51, 4.1976, 1.43875),
    (-4894.9503, 2.9253, 1.51633),
    (4.999, 5.3154, None),  # 5
    (-7.3204, 5.8075, 1.51633),
    (9.6194, 4.8192, 1.43875),
    (-15.5835, 0.5799, None),
    (18.2055, 4.5858, 1.43875),
    (-15.1824, 0.0001, None),  # 10
    (18.0798, 2.8156, 1.43875),
    (-133.1377, 0.0007, None),
    (12.3222, 3.4892, 1.497),
    (-13.1778, 5.8075, 1.61336),
    (10.8352, 3.6857, None),  # 15
    (INF, 0.17, 1.52397),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11067782B2/embodiment-2")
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
