"""US9753256B2/example-4: camera lens, 6 elements, 10.06 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.0226, 1.7, (1.5891, 61.1)),  # 1
    (6.0755, 1.50011, None),
    (-159.897, 2.25009, (1.618, 63.3)),
    (-12.8941, 0.10004, None),
    (5.4931, 2.50002, (1.883, 40.8)),  # 5
    (10.8698, 0.70207, None),
    (INF, 0.2, None),  # 7: stop
    (-899.2125, 0.84998, (1.9229, 18.9)),
    (5.3897, 0.79998, None),
    (-11.9284, 2.9, (1.883, 40.8)),  # 10
    (-7.3561, 0.1, None),
    (8.1255, 2.3, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.45507, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-4")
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
