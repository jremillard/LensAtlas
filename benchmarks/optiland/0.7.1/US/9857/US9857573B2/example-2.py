"""US9857573B2/example-2: telephoto lens, 21 elements, 102.898 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 102.898 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (258.99426, 2.22, (1.83481, 42.72)),  # 1
    (105.99457, 8.37, (1.497, 81.54)),
    (-813.40013, 0.15, None),
    (96.96234, 8.25, (1.43875, 94.66)),
    (-12541.90626, 47.985, None),  # 5
    (-228.16128, 3.72, (1.60562, 43.71)),
    (-38.90795, 1.0, (1.755, 52.32)),
    (-80.70102, 2.3, None),
    (-168.51961, 1.01, (1.59522, 67.73)),
    (24.91505, 3.114, (1.7847, 26.29)),  # 10
    (44.46548, 2.958, None),
    (-68.97092, 1.0, (1.816, 46.62)),
    (198.22555, 29.209, None),
    (70.13675, 5.34, (1.58913, 61.13)),
    (-44.50451, 0.15, None),  # 15
    (38.6817, 6.653, (1.497, 81.54)),
    (-33.05588, 1.0, (1.90043, 37.37)),
    (138.23933, 0.668, None),
    (29.56207, 6.76, (1.58267, 46.42)),
    (-27.52545, 1.0, (1.51742, 52.43)),  # 20
    (21.28674, 2.738, None),
    (INF, 11.087, None),  # 22: stop
    (51.18087, 3.962, (1.497, 81.54)),
    (-58.76135, 0.287, None),
    (-41.01946, 1.0, (1.83481, 42.72)),  # 25
    (-442.07391, 0.15, None),
    (40.21747, 1.01, (1.697, 48.52)),
    (20.72664, 4.266, (1.51742, 52.43)),
    (-43.41757, 7.254, None),
    (117.47452, 1.0, (1.618, 63.33)),  # 30
    (16.99748, 2.597, None),
    (274.37374, 1.01, (1.497, 81.54)),
    (15.00523, 4.204, (1.6935, 53.2)),
    (46.29321, 5.281, None),
    (-252.89772, 3.324, (1.54072, 47.23)),  # 35
    (-48.70676, 35.935, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-2")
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
