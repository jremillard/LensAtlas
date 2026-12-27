"""US8248715B2/example-2: camera lens, 6 elements, 2.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.84, 1.0, (1.755, 52.3)),  # 1
    (4.42, 1.81, None),
    (10.45, 0.8, (1.755, 52.3)),
    (3.22, 2.18, None),
    (9.56, 2.4, (1.9229, 20.9)),  # 5
    (-54.1, 2.31, None),  # 6: stop
    (INF, 0.59, None),
    (9.46, 2.8, (1.755, 52.3)),
    (-3.6, 0.3, None),
    (-3.04, 0.8, (1.9229, 18.9)),  # 10
    (-7.52, 0.1, None),
    (6.88, 2.2, (1.713, 53.9)),
    (-28.81, 2.84, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-2")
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
