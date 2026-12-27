"""US9405106B2/example-2: camera lens, 14 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.67297, 0.19546, (1.72916, 54.68)),  # 1
    (7.653443, 0.00238, None),
    (1.105497, 0.19045, (1.80001, 25.88)),
    (0.585996, 0.14025, None),
    (0.871627, 0.04761, (1.5291, 75.52)),  # 5
    (0.448361, 0.05483, None),
    (0.508067, 0.19045, (1.79999, 25)),
    (0.682492, 0.07251, None),
    (3.216995, 0.04761, (1.47999, 82.14)),
    (0.463854, 0.13442, None),  # 10
    (-0.637649, 0.2099, (1.80001, 48)),
    (-0.551174, 0.01695, None),
    (-0.485594, 0.11359, (1.61266, 36.73)),
    (-0.977088, 0.00238, None),
    (1.252631, 0.33352, (1.497, 81.54)),  # 15
    (-0.501355, 0.04761, (1.75001, 44.35)),
    (-0.687163, 0.17316, None),
    (INF, 0.36651, None),  # 18: stop
    (-66.061965, 0.15518, (1.497, 81.54)),
    (-0.55876, 0.0357, (1.804, 46.58)),  # 20
    (-1.134912, 0.29605, None),
    (1.383731, 0.10962, (1.497, 81.54)),
    (406.379062, 0.04638, None),
    (2.012916, 0.04761, (1.85001, 37.3)),
    (0.876393, 0.31139, None),  # 25
    (1.114441, 0.21602, (1.69931, 46.97)),
    (-5.467531, 0.23806, None),
    (INF, 0.05475, (1.51633, 64.14)),
    (INF, 0.34727, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405106B2/example-2")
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
