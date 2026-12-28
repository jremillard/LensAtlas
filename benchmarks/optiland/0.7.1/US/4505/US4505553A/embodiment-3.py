"""US4505553A/embodiment-3: microscope objective, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.124968

ROWS = [  # radius, thickness, index
    (-2.3317, 0.9809, 1.752),  # 1
    (2.166, 1.0563, 1.84666),
    (-16.0934, 1.1483, None),
    (117.5136, 0.4695, 1.71852),
    (2.8496, 2.6153, 1.43389),  # 5
    (-6.7604, 0.0587, None),
    (10.3999, 0.5869, 1.6935),
    (4.9619, 1.5519, 1.497),
    (-9.4942, 0.0587, None),
    (4.0711, 2.4354, 1.43389),  # 10
    (-4.001, 0.7042, 1.6445),
    (3.0068, 2.1977, 1.617),
    (-6.7936, 0.0587, None),
    (2.3535, 1.2046, 1.497),
    (4.4131, 0.0411, None),  # 15
    (1.0586, 1.2105, 1.60311),
    (0.8346, 0.3286, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4505553A/embodiment-3")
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
