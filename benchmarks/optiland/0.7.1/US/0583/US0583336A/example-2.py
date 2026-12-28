"""US0583336A/example-2: camera lens, 6 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4

ROWS = [  # radius, thickness, index
    (0.3147, 0.0308, 1.57244),  # 1
    (1.5424, 0.0026, None),
    (0.3599, 0.0514, 1.57244),
    (-0.437, 0.0411, 1.57631),
    (0.1954, 0.0514, None),  # 5
    (INF, 0.0514, None),  # 6: stop
    (-0.1954, 0.0411, 1.57631),
    (0.437, 0.0514, 1.57244),
    (-0.3599, 0.0026, None),
    (-1.5424, 0.0308, 1.57244),  # 10
    (-0.3147, 0.8121, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US0583336A/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
