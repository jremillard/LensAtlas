"""US9122038B2/example-8: camera lens, 13 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.96444, 0.1084, (1.7725, 49.6)),  # 1
    (-3.96444, 0.00916, None),
    (1.05829, 0.07426, (1.51633, 64.14)),
    (0.61932, 0.2162, None),
    (-0.98827, 0.03239, (1.51633, 64.14)),  # 5
    (0.82374, 0.13117, None),
    (3.4722, 0.23003, (1.7725, 49.6)),
    (-0.48018, 0.03269, (1.72047, 34.71)),
    (-1.76214, 0.00638, None),
    (INF, 0.00187, None),  # 10
    (0.5909, 0.27661, (1.804, 46.58)),
    (2.48519, 0.0643, (1.673, 38.15)),
    (0.50638, 0.17457, None),
    (INF, 0.23925, None),  # 14: stop
    (-20.34951, 0.04971, (1.755, 52.32)),  # 15
    (-1.3152, 0.0664, None),
    (-0.43128, 0.05185, (1.59551, 39.24)),
    (7.25317, 0.12526, (1.497, 81.54)),
    (-0.57728, 0.00417, None),
    (-3.62464, 0.09119, (1.59522, 67.74)),  # 20
    (-0.95142, 0.00592, None),
    (4.00138, 0.03549, (1.673, 38.15)),
    (0.94623, 0.11662, (1.7725, 49.6)),
    (-4.01703, 0.62324, None),
    (INF, 0.09196, (1.5168, 64.2)),  # 25
    (INF, 0.03997, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122038B2/example-8")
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
