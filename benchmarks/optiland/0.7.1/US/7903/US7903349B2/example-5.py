"""US7903349B2/example-5: camera lens, 5 elements, 6.44 mm, f/4. Optiland 0.7.1.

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
    (-17.87, 0.9, (1.58144, 40.7)),  # 1
    (4.411, 2.22, None),
    (19.01, 1.67, (1.83481, 42.7)),
    (-14.9, 0.2, None),
    (5.633, 2.14, (1.83481, 42.7)),  # 5
    (-46.52, 0.39, None),
    (INF, 0.89, None),  # 7: stop
    (86.95, 0.8, (1.92286, 18.9)),
    (3.171, 0.8, None),
    (6.346, 2.46, (1.83481, 42.7)),  # 10
    (-10.47, 4.99, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-5")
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
