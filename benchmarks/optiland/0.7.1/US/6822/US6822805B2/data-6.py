"""US6822805B2/data-6: microscope objective, 18 elements, 1.8 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 3.24

ROWS = [  # radius, thickness, index
    (2.956, 3.35, 1.508551),  # 1
    (2.56, 0.71, None),
    (-2.266, 3.13, 1.468033),
    (7.9, 14.18, None),
    (96.867, 3.56, 1.468033),  # 5
    (-7.356, 0.93, None),
    (-5.278, 1.26, 1.508551),
    (11.645, 0.48, None),
    (14.597, 3.75, 1.468033),
    (-13.845, 0.11, None),  # 10
    (13.179, 5.16, 1.468033),
    (-11.92, 0.95, None),
    (-9.147, 1.22, 1.508551),
    (17.384, 0.33, None),
    (18.543, 6.09, 1.468033),  # 15
    (-11.843, 0.1, None),
    (-20.276, 1.0, 1.508551),
    (14.645, 0.3, None),
    (15.06, 5.71, 1.468033),
    (-14.276, 0.1, None),  # 20
    (-296.265, 1.0, 1.508551),
    (9.078, 0.22, None),
    (9.221, 5.72, 1.468033),
    (-13.321, 0.3, None),
    (-12.604, 0.96, 1.508551),  # 25
    (-75.401, 0.11, None),
    (12.569, 1.21, 1.508551),
    (5.957, 0.84, None),
    (7.437, 3.15, 1.468033),
    (-67.082, 0.11, None),  # 30
    (8.44, 2.19, 1.468033),
    (18.153, 0.12, None),
    (4.761, 2.28, 1.468033),
    (7.583, 0.1, None),
    (2.617, 2.21, 1.508551),  # 35
    (8.399, 0.49, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6822805B2/data-6")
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
