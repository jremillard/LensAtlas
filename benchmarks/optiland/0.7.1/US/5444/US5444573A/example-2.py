"""US5444573A/example-2: microscope objective, 10 elements, 4.5 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.65

ROWS = [  # radius, thickness, index
    (-7.079, 1.25, 1.51821),  # 1
    (67.9051, 2.78, 1.59551),
    (-9.7705, 17.0784, None),
    (407.0275, 1.0274, 1.6134),
    (10.8692, 4.69, 1.43389),  # 5
    (-6.2194, 1.3, 1.6134),
    (-30.0783, 0.95, None),
    (11.3227, 4.78, 1.43389),
    (-9.4694, 1.2, 1.59551),
    (-14.2443, 0.3, None),  # 10
    (11.4787, 4.06, 1.43389),
    (-9.3593, 1.23, 1.6968),
    (-33.6687, 0.15, None),
    (3.5069, 4.83, 1.6968),
    (1.9916, 0.52175, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5444573A/example-2")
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
