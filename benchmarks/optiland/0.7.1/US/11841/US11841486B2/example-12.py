"""US11841486B2/example-12: telephoto lens, 17 elements, 77.634 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 77.634 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-291.68052, 1.8, (1.64769, 33.79)),  # 1
    (99.99894, 2.5, None),
    (177.5393, 4.0, (1.92119, 23.96)),
    (-250.63993, 0.1, None),
    (83.49241, 3.5, (1.59522, 67.73)),  # 5
    (315.24688, 0.1, None),
    (65.26695, 5.5, (1.55032, 75.5)),
    (230.27246, 0.1, None),
    (117.55484, 1.5, (2.00069, 25.46)),
    (89.18435, 10.01, (1.673, 38.26)),  # 10
    (-205.86865, 1.0, None),
    (-214.55358, 1.5, (1.85896, 22.73)),
    (81.16463, 4.51, (1.62299, 58.16)),
    (301.17897, 7.667, None),
    (INF, 5.0, None),  # 15: stop
    (-44.85924, 1.0, (1.8919, 37.13)),
    (78.2519, 6.01, (1.72916, 54.68)),
    (-44.95132, 0.6, None),
    (-344.73789, 4.0, (1.94595, 17.98)),
    (-48.43416, 1.5, (1.58144, 40.75)),  # 20
    (36.97488, 14.908, None),
    (38.40711, 5.751, (1.59522, 67.73)),
    (-82.40638, 0.1, None),
    (-707.34003, 5.905, (1.8515, 40.78)),
    (-45.35298, 1.36, (1.6727, 32.1)),  # 25
    (27.74475, 1.726, None),
    (31.49767, 9.688, (1.804, 46.53)),
    (-172.72812, 2.1, None),
    (-40.02478, 1.35, (1.48749, 70.44)),
    (129.32128, 21.402, None),  # 30
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-12")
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
