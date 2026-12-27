"""US8248715B2/example-5: camera lens, 6 elements, 2.13 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.13 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.0, 1.91, (1.8348, 42.7)),  # 1
    (4.69, 2.51, None),
    (-67.69, 0.88, (1.755, 52.3)),
    (3.63, 1.77, None),
    (9.45, 2.4, (1.8467, 23.8)),  # 5
    (-17.3, 2.97, None),  # 6: stop
    (INF, 1.17, None),
    (13.16, 2.8, (1.755, 52.3)),
    (-3.8, 0.3, None),
    (-3.33, 0.8, (1.9229, 18.9)),  # 10
    (-8.33, 0.1, None),
    (6.78, 2.2, (1.6779, 55.3)),
    (-23.5, 3.34, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-5")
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
