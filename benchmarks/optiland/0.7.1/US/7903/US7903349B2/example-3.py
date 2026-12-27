"""US7903349B2/example-3: camera lens, 5 elements, 6.54 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.54 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-8.979, 1.0, (1.62004, 36.3)),  # 1
    (7.038, 2.41, None),
    (28.58, 2.04, (1.883, 40.8)),
    (-12.35, 0.2, None),
    (6.886, 3.87, (1.83481, 42.7)),  # 5
    (49.94, 0.14, None),
    (INF, 0.9, None),  # 7: stop
    (19.82, 0.97, (1.92286, 18.9)),
    (3.592, 0.48, None),
    (5.115, 2.68, (1.883, 40.8)),  # 10
    (-39.01, 4.63, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-3")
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
