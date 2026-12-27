"""US7903349B2/example-6: camera lens, 5 elements, 6.44 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.44 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.38, 0.9, (1.58144, 40.7)),  # 1
    (5.545, 1.97, None),
    (13.91, 2.13, (1.83481, 42.7)),
    (-9.145, 0.2, None),
    (5.531, 1.64, (1.83481, 42.7)),  # 5
    (15.41, 0.44, None),
    (INF, 1.0, None),  # 7: stop
    (-33.71, 0.8, (1.92286, 18.9)),
    (3.598, 0.8, None),
    (8.436, 2.64, (1.83481, 42.7)),  # 10
    (-6.219, 5.15, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-6")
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
