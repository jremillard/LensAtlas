"""US5699196A/embodiment-3: microscope objective, 9 elements, 1 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.5

ROWS = [  # radius, thickness, index
    (-1.7243, 0.4, 1.48749),  # 1
    (2.3173, 0.7899, 1.54739),
    (-2.9839, 6.4004, None),
    (8.0614, 0.3, 1.57501),
    (2.2345, 1.16, 1.43388),  # 5
    (-1.6947, 0.4, 1.60342),
    (-9.0041, 0.02, None),
    (3.5237, 0.6487, 1.49782),
    (-5.7762, 0.02, None),
    (1.3133, 1.0138, 1.43388),  # 10
    (-3.532, 0.2, 1.50137),
    (2.519, 0.03, None),
    (0.6827, 0.6401, 1.77072),
    (0.4693, 0.2383, None),
    (INF, 0.17, 1.52216),  # 15
    (INF, -0.08933, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5699196A/embodiment-3")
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
