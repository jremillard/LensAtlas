"""US9541743B2/example-13: camera lens, 14 elements, 10 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.5846, 2.854, (1.65844, 50.88)),  # 1
    (-107.8708, 0.08, None),
    (37.8639, 1.588, (1.63854, 55.38)),
    (13.5679, 4.139, None),
    (-22.8666, 0.767, (1.80518, 25.42)),  # 5
    (28.5108, 3.095, None),
    (-19.1843, 1.195, (1.62299, 58.16)),
    (97.461, 3.17, (1.738, 32.26)),
    (-18.2143, 16.052, None),
    (31.0575, 2.22, (1.72047, 34.71)),  # 10
    (-82.1902, 5.205, None),
    (-53.7384, 0.71, (1.62588, 35.7)),
    (521.601, 20.853, None),
    (26.9488, 1.64, (1.497, 81.54)),
    (-66.8006, 0.794, None),  # 15
    (INF, 1.985, None),  # 16: stop
    (-20.6337, 1.191, (1.51742, 52.43)),
    (16.1202, 0.578, None),
    (63.905, 3.273, (1.48749, 70.24)),
    (-8.0167, 0.02, None),  # 20
    (-7.9511, 1.195, (1.7725, 49.6)),
    (32.0361, 3.187, (1.497, 81.54)),
    (-16.6166, 1.182, None),
    (86.6528, 4.268, (1.497, 81.54)),
    (-14.4437, 0.474, None),  # 25
    (35.0914, 1.985, (1.497, 81.54)),
    (-70.4236, 7.152, None),
    (INF, 27.789, (1.51633, 64.14)),
    (INF, 1.191, (1.50847, 61.19)),
    (INF, 0.001684, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-13")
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
