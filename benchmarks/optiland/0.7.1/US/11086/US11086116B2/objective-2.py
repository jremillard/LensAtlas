"""US11086116B2/objective-2: microscope objective, 15 elements, 4.4999 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 12.5997

ROWS = [  # radius, thickness, index
    (9.7165, 1.9211, 1.8629),  # 1
    (12.4297, 0.1543, None),
    (9.4625, 2.4163, 2.01169),
    (11.8178, 1.428, None),
    (14.9856, 1.6889, 1.92336),  # 5
    (4.7006, 4.4902, None),
    (-4.5329, 0.9597, 1.64132),
    (63.0583, 4.834, 1.57098),
    (-7.07, 0.1, None),
    (26.8537, 5.1722, 1.43986),  # 10
    (-8.7011, 0.5499, 1.64132),
    (25.747, 3.3108, 1.43986),
    (-20.849, 0.2, None),
    (14.5521, 4.8864, 1.57098),
    (-36.3121, 0.55, 1.67717),  # 15
    (10.6868, 5.8926, 1.43986),
    (-28.3662, 0.1291, None),
    (14.0215, 3.3954, 1.57098),
    (-148.2292, 0.125, None),
    (5.1311, 3.0356, 1.83945),  # 20
    (5.3154, 0.125, None),
    (4.4542, 3.4899, 2.01169),
    (1.5569, 0.4, 1.52458),
    (INF, 0.1582, 1.51793),
    (INF, 0.17, 1.52626),  # 25
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11086116B2/objective-2")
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
