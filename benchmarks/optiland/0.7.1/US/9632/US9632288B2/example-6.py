"""US9632288B2/example-6: camera lens, 6 elements, 4.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.6671, 1.80002, (1.755, 52.3)),  # 1
    (2.7956, 1.35002, None),
    (12.0154, 2.20002, (1.618, 63.3)),
    (-52.055, 0.25, None),
    (INF, 1.32455, None),  # 5: stop
    (30.9952, 1.20002, (1.9229, 18.9)),
    (8.9401, 0.46002, None),
    (INF, 2.59995, (1.883, 40.8)),
    (-5.8769, 0.10724, None),
    (7.9636, 3.04999, (1.618, 63.3)),  # 10
    (-7.9636, 0.79999, None),
    (-8.5429, 0.85006, (1.9591, 17.5)),
    (-82.9671, 0.4, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 4.05296, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632288B2/example-6")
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
