"""US4279477A/embodiment-8: microscope objective, 6 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (1.4729, 0.2455, 1.51728),  # 1
    (-5.499, 0.0307, None),
    (1.1274, 0.1362, 1.48749),
    (-1.3788, 0.1049, 1.64769),
    (2.4746, 1.1243, None),  # 5
    (0.9062, 0.1105, 1.61342),
    (-0.6175, 0.0417, 1.717),
    (-1.8758, 0.0061, None),
    (0.3065, 0.251, 1.56873),
    (0.1962, -0.01293, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4279477A/embodiment-8")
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
