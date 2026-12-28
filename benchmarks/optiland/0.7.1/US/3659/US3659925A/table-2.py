"""US3659925A/table-2: microscope objective, 5 elements, 72.986 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 10.22

ROWS = [  # radius, thickness, index
    (15.5, 3.463, 1.69669),  # 1
    (-15.5, 1.5, 1.74054),
    (100.16, 14.47, None),
    (-9.886, 1.09, 1.64316),
    (4.843, 2.326, 1.71715),  # 5
    (-19.61, 5.84, None),
    (-6.1617, 1.5, 1.69669),
    (INF, 9.48, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3659925A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
