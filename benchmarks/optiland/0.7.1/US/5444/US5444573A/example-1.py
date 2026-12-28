"""US5444573A/example-1: microscope objective, 10 elements, 4.5 mm, NA 0.85. Optiland 0.7.1.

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
    (-7.1523, 1.25, 1.51821),  # 1
    (43.7916, 2.7935, 1.58144),
    (-9.8259, 17.3221, None),
    (105.0178, 1.0, 1.6134),
    (11.0633, 4.69, 1.43389),  # 5
    (-6.3106, 1.2, 1.6134),
    (-36.7613, 0.95, None),
    (12.3591, 4.78, 1.43389),
    (-8.5818, 1.2, 1.49782),
    (-14.6039, 0.3, None),  # 10
    (10.8491, 4.06, 1.43389),
    (-9.6017, 1.1, 1.6134),
    (-62.099, 0.15, None),
    (3.5087, 4.8303, 1.6968),
    (2.008, 0.52173, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5444573A/example-1")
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
