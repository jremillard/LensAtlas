"""US3749478A/example-2: camera lens, 5 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4011, 0.0472, (1.58913, 61.11)),  # 1
    (2.3231, 0.0042, None),
    (0.3213, 0.0336, (1.56873, 63.16)),
    (0.5016, 0.0025, None),
    (0.3406, 0.0639, (1.70154, 41.1)),  # 5
    (0.4159, 0.0261, None),
    (0.845, 0.0389, (1.7847, 26.22)),
    (0.196, 0.1127, None),
    (INF, 0.1451, None),  # 9: stop
    (0.6486, 0.0255, (1.7847, 26.22)),  # 10
    (1.7995, 0.4287, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3749478A/example-2")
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
