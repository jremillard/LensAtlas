"""US3925910A/example-2: microscope objective, 9 elements, 10.26 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.208

ROWS = [  # radius, thickness, index
    (-7.1, 4.27, 1.58144),  # 1
    (-10.15, 7.0, None),
    (18.95, 3.3, 1.48656),
    (-16.96, 0.25, None),
    (6.11, 4.05, 1.48656),  # 5
    (-23.38, 0.99, 1.57309),
    (3.71, 3.2, None),
    (-4.29, 3.07, 1.6393),
    (9.58, 3.46, 1.618),
    (-7.85, 0.37, None),  # 10
    (11.28, 2.33, 1.48656),
    (-12.17, 1.02, 1.54869),
    (-26.22, 0.15, None),
    (5.1, 2.21, 1.56384),
    (8.33, 5.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3925910A/example-2")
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
