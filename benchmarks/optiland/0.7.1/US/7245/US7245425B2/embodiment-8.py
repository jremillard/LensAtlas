"""US7245425B2/embodiment-8: microscope objective, 9 elements, 10 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12

ROWS = [  # radius, thickness, index
    (-12.655, 2.0, 1.5688),  # 1
    (16.113, 5.0, 1.7495),
    (-42.654, 16.9, None),
    (174.644, 2.0, 1.6126),
    (20.894, 7.5, 1.4978),  # 5
    (-13.67, 2.0, 1.7552),
    (-25.286, 0.1, None),
    (18.137, 7.0, 1.43385),
    (-23.57, 2.0, 1.6126),
    (INF, 0.2, None),  # 10
    (14.983, 4.3, 1.4978),
    (56.82, 0.1, None),
    (10.602, 8.3, 1.7727),
    (8.301, 4.1, None),
    (INF, 0.17, 1.523),  # 15
    (INF, -0.00794, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7245425B2/embodiment-8")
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
