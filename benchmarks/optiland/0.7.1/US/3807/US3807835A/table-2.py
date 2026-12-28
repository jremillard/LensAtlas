"""US3807835A/table-2: microscope eyepiece, 6 elements, 16.126 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 0.80632

ROWS = [  # radius, thickness, index
    (-57.67, 1.802, 1.78472),  # 1
    (39.257, 5.517, 1.6209),
    (-18.29, 0.5, None),
    (147.398, 4.941, 1.6209),
    (-44.428, 0.5, None),  # 5
    (30.87, 8.519, 1.6209),
    (69.122, 41.39, None),
    (-38.3, 2.501, 1.78472),
    (-19.075, 1.801, 1.51742),
    (214.5, -25.72, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3807835A/table-2")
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
