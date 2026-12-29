"""US6330115B1/claim-8: eyepiece, 5 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 1.249

ROWS = [  # radius, thickness, index
    (INF, 21.3813, None),  # 1: stop
    (197.204, 2.3, 1.812653),
    (36.763, 7.4, 1.776855),
    (-24.107, 0.25, None),
    (34.532, 3.7, 1.808207),  # 5
    (INF, 2.7, None),
    (-30.176, 6.0, 1.812653),
    (-360.785, 33.7931, None),
    (31.101, 7.3, 1.812653),
    (34.196, -21.45996, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6330115B1/claim-8")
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
