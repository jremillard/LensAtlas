"""US2363712A/example-1: camera lens, 5 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6433, 0.0578, (1.644, 48.3)),  # 1
    (1.69, 0.0, None),
    (0.3707, 0.0852, (1.613, 53.3)),
    (1.469, 0.0216, None),
    (INF, 0.02, None),  # 5: stop
    (-2.444, 0.0152, (1.652, 33.5)),
    (0.413, 0.0406, None),
    (2.93, 0.0155, (1.641, 29.9)),
    (0.4512, 0.066, None),
    (0.852, 0.0568, (1.644, 48.3)),  # 10
    (-0.5847, 0.7477, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2363712A/example-1")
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
