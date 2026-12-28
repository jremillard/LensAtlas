"""US5808807A/embodiment-2: microscope objective, 6 elements, 10 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8

ROWS = [  # radius, thickness, index
    (13.086, 1.0, 1.8046),  # 1
    (10.165, 13.226, None),
    (12.824, 1.5, 1.8607),
    (20.655, 17.02, None),
    (17.794, 2.5, 1.62),  # 5
    (-8.402, 2.5, 1.8046),
    (8.5, 6.0, 1.7276),
    (-27.195, 2.147, None),
    (4.909, 5.923, 1.7529),
    (4.087, 1.12, None),  # 10
    (INF, 0.17, 1.5222),
    (INF, 0.10076, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5808807A/embodiment-2")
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
