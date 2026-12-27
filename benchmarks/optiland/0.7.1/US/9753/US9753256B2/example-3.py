"""US9753256B2/example-3: camera lens, 6 elements, 9.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4317, 1.82, (1.5891, 61.1)),  # 1
    (5.9483, 1.70296, None),
    (-259.9002, 2.30076, (1.618, 63.3)),
    (-12.6016, 0.1, None),
    (5.7847, 2.5, (1.883, 40.8)),  # 5
    (10.9945, 0.85285, None),
    (INF, 0.29614, None),  # 7: stop
    (-77.7245, 0.84974, (1.9229, 18.9)),
    (5.8504, 0.80282, None),
    (-11.8594, 2.5, (1.883, 40.8)),  # 10
    (-6.755, 0.10068, None),
    (8.2135, 2.30316, (1.618, 63.3)),
    (-60.0, 4.8, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.12396, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-3")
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
