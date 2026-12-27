"""US9986157B2/embodiment-3: camera lens, 6 elements, 6.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 6.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.78, 1.6, (1.5395, 65.5)),  # 1
    (5.07, 3.54, None),
    (-13.7, 2.3, (1.6944, 30.5)),
    (-8.7, 5.02, None),
    (4.56, 2.0, (1.5002, 66.1)),  # 5
    (-9.58, 0.25, None),
    (INF, 1.0, None),  # 7: stop
    (-4.48, 1.5, (1.7552, 27.6)),
    (7.2, 0.7, None),
    (-91.89, 1.5, (1.7318, 45.8)),  # 10
    (-5.06, 0.2, None),
    (7.72, 1.5, (1.6408, 56.6)),
    (25.0, 2.22, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 3.0, None),  # 15
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.15, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9986157B2/embodiment-3")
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
