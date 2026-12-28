"""US5699196A/embodiment-2: microscope objective, 9 elements, 1 mm, NA 0.75. Optiland 0.7.1.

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
    (-1.6614, 0.38, 1.48749),  # 1
    (2.3057, 1.0873, 1.56882),
    (-3.1994, 6.8005, None),
    (9.5621, 0.22, 1.58144),
    (2.4155, 1.2601, 1.43425),  # 5
    (-1.5994, 0.18, 1.57501),
    (-7.3518, 0.02, None),
    (2.4624, 0.6554, 1.49782),
    (-9.5013, 0.02, None),
    (1.2674, 1.0324, 1.43425),  # 10
    (-3.6359, 0.18, 1.50137),
    (1.7404, 0.03, None),
    (0.6336, 0.5618, 1.77278),
    (0.4204, 0.218, None),
    (INF, 0.17, 1.52216),  # 15
    (INF, -0.08923, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5699196A/embodiment-2")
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
