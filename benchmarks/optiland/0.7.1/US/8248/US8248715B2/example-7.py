"""US8248715B2/example-7: camera lens, 6 elements, 2.14 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.14 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.54, 1.0, (1.7725, 49.6)),  # 1
    (3.31, 1.64, None),
    (18.12, 0.9, (1.788, 47.4)),
    (3.57, 0.8, None),
    (9.37, 2.1, (1.9229, 20.9)),  # 5
    (-17.44, 2.26, None),  # 6: stop
    (INF, 0.53, None),
    (21.28, 2.45, (1.755, 52.3)),
    (-3.38, 0.44, None),
    (-2.75, 1.0, (1.9229, 18.9)),  # 10
    (-5.39, 0.1, None),
    (10.84, 2.2, (1.713, 53.9)),
    (-9.17, 3.72, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-7")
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
