"""US7245425B2/embodiment-9: microscope objective, 10 elements, 10 mm, NA 0.65. Optiland 0.7.1.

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
    (-13.216, 1.7, 1.5688),  # 1
    (15.375, 5.3, 1.6889),
    (-42.995, 10.9, None),
    (68.199, 1.8, 1.6126),
    (18.5, 9.0, 1.43385),  # 5
    (-14.392, 2.0, 1.8052),
    (-23.666, 0.1, None),
    (19.81, 8.5, 1.43385),
    (-19.81, 1.8, 1.6126),
    (45.0, 4.0, 1.569),  # 10
    (-37.0, 0.2, None),
    (15.102, 4.3, 1.569),
    (26.52, 0.1, None),
    (9.816, 7.4, 1.804),
    (7.603, 4.2, None),  # 15
    (INF, 0.17, 1.523),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7245425B2/embodiment-9")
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
