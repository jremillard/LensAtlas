"""US4322136A/example-5: microscope objective, 8 elements, 1 mm, NA 0.3. Optiland 0.7.1.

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
    (0.616, 0.135, 1.729),  # 1
    (7.687, 0.011, None),
    (0.421, 0.181, 1.487),
    (-2.66, 0.093, 1.676),
    (0.227, 0.25, None),  # 5
    (-0.287, 0.277, 1.74),
    (2.398, 0.257, 1.434),
    (-0.484, 0.011, None),
    (1.552, 0.15, 1.497),
    (-0.884, 0.011, None),  # 10
    (0.827, 0.129, 1.487),
    (3.4, 0.011, None),
    (0.601, 0.152, 1.834),
    (0.871, 0.34296, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4322136A/example-5")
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
