"""US5144475A/table-4: microscope objective, 5 elements, 15 mm, NA 0.16667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.29806  # um
STOP = 1  # not given here
EPD = 4.9994

ROWS = [  # radius, thickness, index
    (8.3, 5.0, 1.454404),  # 1
    (-8.06, 0.65, None),
    (-6.29, 4.6, 1.488346),
    (3.5, 0.1, None),
    (3.217, 5.0, 1.454404),  # 5
    (-3.206, 0.1, None),
    (-2.87, 3.25, 1.488346),
    (-7.638, 0.1, None),
    (5.852, 4.1, 1.488346),
    (2.918, 2.00198, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5144475A/table-4")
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
