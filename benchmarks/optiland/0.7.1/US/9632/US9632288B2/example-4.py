"""US9632288B2/example-4: camera lens, 6 elements, 4.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.1155, 1.6, (1.9037, 31.3)),  # 1
    (3.1192, 1.49997, None),
    (41.2568, 2.39996, (1.9037, 31.3)),
    (-8.4159, 2.17776, None),
    (INF, 0.3, None),  # 5: stop
    (27.2885, 0.9, (1.9229, 18.9)),
    (7.3729, 0.4, None),
    (INF, 2.40003, (1.883, 40.8)),
    (-5.9849, 0.10724, None),
    (6.7264, 3.00002, (1.618, 63.3)),  # 10
    (-6.7149, 0.8, None),
    (-5.9844, 0.7, (1.9229, 18.9)),
    (INF, 2.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.6046, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632288B2/example-4")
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
