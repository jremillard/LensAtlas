"""US5159492A/table-8: microscope objective, 6 elements, 150 mm, NA 0.01667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9989

ROWS = [  # radius, thickness, index
    (6.9, 1.45, 1.454404),  # 1
    (-25.393, 0.1, None),
    (-15.91, 0.9, 1.488346),
    (10.11, 0.1, None),
    (6.643, 2.2, 1.454404),  # 5
    (-7.91, 0.68, None),
    (-6.07, 3.55, 1.488346),
    (22.167, 9.5, None),
    (-1.695, 0.9, 1.488346),
    (2.423, 10.15, None),  # 10
    (1244.835, 1.6, 1.454404),
    (-6.272, 13.73169, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5159492A/table-8")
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
