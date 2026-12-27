"""US9429739B2/embodiment-3: camera lens, 6 elements, 2.402 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.402 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0, 0.7, (1.79, 54.32)),  # 1: stop
    (2.98, 2.04, None),
    (5.336, 0.6, (2.05, 46)),
    (2.98, 3.477516, None),
    (-14.021, 1.4, (1.8366, 25.2)),  # 5
    (-5.154, 0.18765, None),
    (INF, 0.4, None),
    (INF, 2.996662, None),
    (871.324, 1.4, (1.6088, 70.84)),
    (-7.966, 0.1, None),  # 10
    (12.661, 0.6, (1.9467, 22.32)),
    (4.069, 4.3, (1.7696, 65.29)),
    (-16.77, 4.0, None),
    (INF, 0.75, (1.5168, 64.2)),
    (INF, 0.99, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9429739B2/embodiment-3")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
