"""US6330115B1/claim-7: eyepiece, 6 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1
EPD = 1.2521

ROWS = [  # radius, thickness, index
    (INF, 20.6265, None),  # 1: stop
    (-42.839, 2.8, 1.812653),
    (557.68, 6.6, 1.622872),
    (-24.107, 0.2, None),
    (51.491, 7.0, 1.776855),  # 5
    (-51.491, 0.2, None),
    (31.483, 4.66, 1.808207),
    (87.877, 3.34, None),
    (-50.681, 2.0, 1.812653),
    (50.681, 33.8364, None),  # 10
    (31.101, 7.3, 1.812653),
    (34.196, -21.45995, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6330115B1/claim-7")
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
