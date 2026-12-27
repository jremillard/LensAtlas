"""US9612426B2/example-4: camera lens, 10 elements, 1 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.33488, 0.073, (1.77751, 32.25)),  # 1
    (-48.466927, 0.0216, None),
    (0.584839, 0.0771, (1.835, 39.76)),
    (0.931558, 0.111, None),
    (2.436491, 0.0332, (1.58001, 40)),  # 5
    (0.273881, 0.0316, None),
    (0.289272, 0.1164, (1.59522, 67.74)),
    (-0.688525, 0.0159, (1.71691, 29.15)),
    (0.317666, 0.0853, None),
    (INF, 0.1057, None),  # 10: stop
    (-0.26737, 0.018, (1.84661, 23.78)),
    (-0.592881, 0.0478, (1.92286, 20.88)),
    (-0.348817, 0.0013, None),
    (3.009404, 0.0782, (1.72262, 55.37)),
    (-0.511751, 0.0755, None),  # 15
    (2.16982, 0.0744, (1.497, 81.54)),
    (-1.032234, 0.0265, (1.58144, 40.75)),
    (-5.094944, 0.5082, None),
    (INF, 0.0133, (1.5168, 64.2)),
    (INF, 0.0027, None),  # 20
    (INF, 0.0172, (1.5168, 64.2)),
    (INF, 0.0784, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612426B2/example-4")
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
