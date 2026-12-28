"""US11300792B2/embodiment-5: camera lens, 5 elements, 16.9 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 16.9 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 15.0, None),  # 1: stop
    (16.847, 4.773, (1.734, 51.494)),
    (-64.779, 0.1789, None),
    (12.51, 3.42, (1.631, 23.416)),
    (5.116, 2.783, None),  # 5
    (14.5, 6.3713, (1.622, 53.199)),
    (-50.44, 0.3346, None),
    (18.867, 4.39, (1.4565, 90.2697)),
    (-19.97, 0.103, None),
    (9.3285, 1.497, (1.6497, 21.45)),  # 10
    (5.1716, 3.1349, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300792B2/embodiment-5")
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
