"""US5444573A/example-3: microscope objective, 10 elements, 4.5 mm, NA 0.85. Optiland 0.7.1.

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
    (-6.4252, 1.25, 1.51821),  # 1
    (INF, 2.5, 1.59551),
    (-8.653, 15.9842, None),
    (-30.3289, 1.0, 1.52682),
    (7.2959, 5.06, 1.43389),  # 5
    (-6.9882, 1.15, 1.6134),
    (-16.2512, 1.0, None),
    (15.6299, 3.5, 1.497),
    (-11.4045, 1.1, 1.52682),
    (6.562, 5.3, 1.497),  # 10
    (-22.6787, 0.13, None),
    (6.5062, 2.95, 1.497),
    (30.0755, 0.11, None),
    (3.6306, 4.8656, 1.51633),
    (1.8469, 0.5218, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5444573A/example-3")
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
