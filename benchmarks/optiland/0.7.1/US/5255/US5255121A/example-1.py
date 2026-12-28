"""US5255121A/example-1: eyepiece, 7 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.12501

ROWS = [  # radius, thickness, index
    (97.2143, 3.0, 1.7552),  # 1
    (38.1555, 4.5, None),
    (-675.2436, 4.5, 1.7552),
    (-51.9734, 8.001, None),
    (INF, 14.4967, None),  # 5
    (-68.3048, 3.5, 1.7552),
    (92.832, 3.8, None),
    (258.591, 6.7, 1.60311),
    (-34.6242, 0.2, None),
    (77.0584, 5.5, 1.697),  # 10
    (-90.5779, 0.15, None),
    (22.9329, 7.8, 1.6779),
    (-224.4094, 2.0, 1.84666),
    (39.6789, 19.26236, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5255121A/example-1")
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
