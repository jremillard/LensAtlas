"""US9986157B2/embodiment-4: camera lens, 6 elements, 6.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 6.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.98, 1.55, (1.5276, 61.2)),  # 1
    (4.91, 2.44, None),
    (-9.45, 2.21, (1.744, 44.9)),
    (-8.49, 5.5, None),
    (5.6, 1.97, (1.6208, 60.3)),  # 5
    (-16.96, 1.57, None),
    (INF, 0.6, None),  # 7: stop
    (-4.78, 1.47, (1.7418, 28.1)),
    (7.93, 0.3, None),
    (100.0, 1.48, (1.6813, 50.9)),  # 10
    (-6.66, 0.1, None),
    (13.86, 1.55, (1.6204, 60.3)),
    (-12.17, 2.74, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 3.0, None),  # 15
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.15, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9986157B2/embodiment-4")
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
