"""US2502508A/example-1: camera lens, 4 elements, 1 mm, f/2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1 / 2.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3774, 0.081, (1.6225, 60.4)),  # 1
    (-6.0607, 0.059, None),
    (INF, 0.05, None),  # 3: stop
    (-0.5556, 0.038, (1.62266, 36)),
    (0.303, 0.114, None),  # 5
    (1.0106, 0.09, (1.6138, 57.5)),
    (-0.2334, 0.03, (1.51414, 56.5)),
    (-0.5379, 0.763, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2502508A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
