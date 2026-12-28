"""US5159492A/table-10: microscope objective, 4 elements, 150 mm, NA 0.01667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 5.0005

ROWS = [  # radius, thickness, index
    (6.885, 1.9, 1.454404),  # 1
    (-6.032, 0.2, None),
    (-5.592, 6.0, 1.488346),
    (14.981, 15.6, None),
    (-2.048, 0.9, 1.488346),  # 5
    (3.67, 9.9, None),
    (-163.9, 1.55, 1.488346),
    (-6.486, 8.84362, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5159492A/table-10")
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
