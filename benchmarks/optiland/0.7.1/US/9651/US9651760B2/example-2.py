"""US9651760B2/example-2: telephoto lens, 13 elements, 100 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 100 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (162.0569, 4.1037, (1.48749, 70.24)),  # 1
    (-824.4278, 0.0556, None),
    (69.3059, 6.7493, (1.48749, 70.24)),
    (412.4028, 0.3933, None),
    (66.2963, 8.0791, (1.497, 81.54)),  # 5
    (-177.8554, 2.7833, (1.788, 47.37)),
    (100.552, 1.2652, None),
    (52.1313, 3.2997, (1.788, 47.37)),
    (32.5626, 8.3394, (1.497, 81.54)),
    (2249.8073, 5.53, None),  # 10
    (-185.551, 5.3523, (1.92286, 18.9)),
    (-116.8106, 4.0497, (1.48749, 70.24)),
    (30.8514, 11.81, None),
    (INF, 0.1501, None),  # 14: stop
    (34.6128, 2.2294, (1.883, 40.76)),  # 15
    (25.4105, 6.2478, (1.59522, 67.73)),
    (-83.0447, 2.1126, None),
    (82.5951, 8.1978, (1.84666, 23.88)),
    (131.9355, 4.3777, (1.744, 44.79)),
    (16.9566, 8.3394, None),  # 20
    (19.6778, 7.8486, (1.497, 81.54)),
    (37.4682, 12.6535, None),
    (INF, 1.1119, (1.51633, 64.14)),
    (INF, 3.3577, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9651760B2/example-2")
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
