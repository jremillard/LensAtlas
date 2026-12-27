"""US8248715B2/example-3: camera lens, 6 elements, 2.14 mm. Optiland 0.7.1.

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
    (16.57, 1.0, (1.755, 52.3)),  # 1
    (3.22, 1.38, None),
    (9.38, 0.8, (1.755, 52.3)),
    (2.85, 0.81, None),
    (7.17, 2.12, (1.9229, 20.9)),  # 5
    (-20.98, 1.66, None),  # 6: stop
    (INF, 0.2, None),
    (11.14, 2.5, (1.755, 52.3)),
    (-2.96, 0.4, None),
    (-2.4, 1.0, (1.9229, 18.9)),  # 10
    (-4.81, 0.1, None),
    (5.77, 2.2, (1.713, 53.9)),
    (-29.8, 2.09, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-3")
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
