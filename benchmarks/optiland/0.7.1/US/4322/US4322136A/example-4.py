"""US4322136A/example-4: microscope objective, 8 elements, 1 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius, thickness, index
    (0.702, 0.144, 1.623),  # 1
    (-10.967, 0.011, None),
    (0.417, 0.205, 1.434),
    (-3.761, 0.107, 1.645),
    (0.239, 0.207, None),  # 5
    (-0.323, 0.3, 1.785),
    (-3.59, 0.278, 1.517),
    (-0.606, 0.011, None),
    (1.878, 0.164, 1.497),
    (-1.039, 0.011, None),  # 10
    (0.99, 0.161, 1.497),
    (49.84, 0.011, None),
    (0.627, 0.192, 1.804),
    (0.729, 0.36907, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4322136A/example-4")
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
