"""US5144475A/table-3: microscope objective, 6 elements, 15 mm, NA 0.16667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9987

ROWS = [  # radius, thickness, index
    (10.71, 5.5, 1.454404),  # 1
    (-10.7, 1.35, None),
    (-7.0, 4.05, 1.488346),
    (4.03, 0.1, None),
    (3.616, 3.95, 1.454404),  # 5
    (-3.785, 0.1, None),
    (-3.422, 5.0, 1.488346),
    (-6.9, 0.1, None),
    (6.412, 5.0, 1.454404),
    (-6.07, 0.1, None),  # 10
    (-3.422, 0.9, 1.488346),
    (5.35, 2.02703, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5144475A/table-3")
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
