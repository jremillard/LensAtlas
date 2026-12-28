"""US4501474A/embodiment-2: microscope objective, 8 elements, 0.878 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius, thickness, index
    (0.1933, 0.0365, 1.497),  # 1
    (-0.8237, 0.0146, 1.56444),
    (5.3797, 0.0024, None),
    (0.1338, 0.0122, 1.74),
    (0.078, 0.0603, 1.497),  # 5
    (0.1583, 0.0465, None),
    (-0.1627, 0.0122, 1.713),
    (0.1366, 0.0386, 1.6398),
    (-0.1305, 0.1286, None),
    (-0.0815, 0.0154, 1.53375),  # 10
    (0.1644, 0.1227, None),
    (0.572, 0.0294, 1.6223),
    (-0.1658, 0.0666, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-2")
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
