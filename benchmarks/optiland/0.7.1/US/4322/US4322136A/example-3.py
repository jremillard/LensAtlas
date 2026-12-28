"""US4322136A/example-3: microscope objective, 7 elements, 1 mm, NA 0.3. Optiland 0.7.1.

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
    (0.647, 0.171, 1.67),  # 1
    (-7.92, 0.011, None),
    (0.388, 0.176, 1.497),
    (-2.365, 0.129, 1.719),
    (0.204, 0.125, None),  # 5
    (-0.278, 0.316, 1.74),
    (2.101, 0.152, 1.497),
    (-0.503, 0.011, None),
    (1.361, 0.096, 1.497),
    (-0.857, 0.011, None),  # 10
    (0.615, 0.203, 1.723),
    (3.864, 0.36611, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4322136A/example-3")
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
