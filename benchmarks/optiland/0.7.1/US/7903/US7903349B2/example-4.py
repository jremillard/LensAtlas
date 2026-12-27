"""US7903349B2/example-4: camera lens, 5 elements, 6.08 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.08 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.31, 0.93, (1.58144, 40.7)),  # 1
    (6.168, 2.11, None),
    (33.55, 2.18, (1.883, 40.8)),
    (-8.84, 0.2, None),
    (4.94, 2.35, (1.883, 40.8)),  # 5
    (10.71, 0.17, None),
    (INF, 0.96, None),  # 7: stop
    (20.01, 1.0, (2.14352, 17.8)),
    (3.281, 0.6, None),
    (6.086, 2.97, (1.883, 40.8)),  # 10
    (-8.518, 3.73, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-4")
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
