"""US9753256B2/example-8: camera lens, 6 elements, 10.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.0, 1.29999, (1.5891, 61.1)),  # 1
    (6.7473, 1.69999, None),
    (32.8984, 2.29999, (1.618, 63.3)),
    (-14.2287, 0.19999, None),
    (5.554, 2.5, (1.883, 40.8)),  # 5
    (8.4699, 0.5, None),
    (INF, 0.34338, None),  # 7: stop
    (-112.8004, 0.8, (1.9229, 18.9)),
    (5.8224, 0.8, None),
    (-10.0632, 2.5, (1.883, 40.8)),  # 10
    (-6.475, 0.2, None),
    (8.6908, 2.3, (1.618, 63.3)),
    (-80.0, 5.95709, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-8")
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
