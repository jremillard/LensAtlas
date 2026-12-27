"""US7903349B2/example-2: camera lens, 5 elements, 6.54 mm, f/2. Optiland 0.7.1.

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
    (-11.04, 1.0, (1.65412, 39.7)),  # 1
    (6.594, 2.89, None),
    (32.9, 1.9, (1.83481, 42.7)),
    (-11.75, 0.2, None),
    (7.007, 3.78, (1.83481, 42.7)),  # 5
    (44.49, 0.15, None),
    (INF, 0.92, None),  # 7: stop
    (25.86, 0.8, (1.92286, 18.9)),
    (3.943, 0.62, None),
    (6.072, 2.61, (1.83481, 42.7)),  # 10
    (-16.11, 5.58, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-2")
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
