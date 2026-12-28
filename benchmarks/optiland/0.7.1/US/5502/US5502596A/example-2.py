"""US5502596A/example-2: microscope objective, 13 elements, 4.5 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius, thickness, index
    (11.548, 4.0001, 1.7865),  # 1
    (-15.8403, 1.0011, 1.50847),
    (5.6613, 5.5936, None),
    (-3.8298, 2.82, 1.50847),
    (14.358, 7.7481, 1.43875),  # 5
    (-7.8936, 0.4, None),
    (36.723, 1.0, 1.51633),
    (11.4926, 5.5, 1.43875),
    (-15.1902, 0.2, None),
    (34.3387, 1.0, 1.52944),  # 10
    (9.5103, 6.8, 1.43875),
    (-7.8375, 1.0, 1.6134),
    (427.9076, 0.201, None),
    (8.9533, 2.8, 1.497),
    (174.4681, 0.2, None),  # 15
    (5.3748, 2.6, 1.56907),
    (11.564, 0.2, None),
    (4.2001, 3.2, 1.7865),
    (1.079, 0.7, 1.51633),
    (INF, 0.16, 1.51548),  # 20
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5502596A/example-2")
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
