"""US7245425B2/embodiment-7: microscope objective, 10 elements, 10 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 13

ROWS = [  # radius, thickness, index
    (-12.863, 1.7, 1.5688),  # 1
    (15.359, 5.3, 1.6889),
    (-34.91, 10.9, None),
    (-117.68, 1.8, 1.6126),
    (18.458, 9.0, 1.4978),  # 5
    (-13.612, 2.0, 1.8052),
    (-22.761, 0.1, None),
    (20.543, 8.5, 1.43385),
    (-20.543, 1.8, 1.6126),
    (44.998, 4.0, 1.569),  # 10
    (-41.984, 0.2, None),
    (17.85, 4.3, 1.569),
    (46.767, 0.1, None),
    (9.816, 7.4, 1.804),
    (7.603, 5.0, None),  # 15
    (INF, 0.17, 1.523),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7245425B2/embodiment-7")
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
