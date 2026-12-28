"""US11402618B2/embodiment-3: microscope objective, 8 elements, 45 mm, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (14.5782, 2.561, 1.49846),  # 1
    (-298.0967, 2.7071, None),
    (14.2892, 2.7047, 1.43986),
    (-18.625, 1.0, 1.48769),
    (26.1604, 0.2, None),  # 5
    (8.7004, 2.5754, 1.43986),
    (-525.6645, 2.4838, 1.77621),
    (5.9627, 3.2849, None),
    (-12.166, 1.261, 1.69979),
    (7.9967, 13.47, 1.49846),  # 10
    (-19.2275, 1.0, None),
    (14.9766, 2.4515, 1.51825),
    (-49.7449, 13.3561, None),
    (INF, 0.17, 1.52626),
    (INF, 0.0031, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402618B2/embodiment-3")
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
