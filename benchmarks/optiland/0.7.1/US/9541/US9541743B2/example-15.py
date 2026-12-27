"""US9541743B2/example-15: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-308.9615, 0.685, (1.80518, 25.42)),  # 1
    (17.4931, 3.669, (1.72047, 34.71)),
    (-55.4171, 0.062, None),
    (22.1462, 1.813, (1.7725, 49.6)),
    (196.1507, 1.24, None),  # 5
    (54.9244, 0.558, (1.618, 63.33)),
    (9.494, 2.361, None),
    (-18.7868, 0.499, (1.48749, 70.23)),
    (10.5135, 1.382, (1.738, 32.26)),
    (29.6141, 10.588, None),  # 10
    (INF, 1.861, None),  # 11: stop
    (-10.2665, 0.465, (1.7859, 44.2)),
    (16.9441, 0.012, None),
    (17.3787, 2.343, (1.51742, 52.43)),
    (-17.3787, 3.715, None),  # 15
    (46.7497, 1.159, (1.80518, 25.42)),
    (-46.7497, 8.042, None),
    (16.1146, 2.693, (1.497, 81.54)),
    (-135.8991, 4.532, None),
    (-96.4823, 0.561, (1.7859, 44.2)),  # 20
    (11.8321, 3.138, (1.497, 81.54)),
    (-16.0758, 0.091, None),
    (41.93, 1.381, (1.58913, 61.14)),
    (-41.93, 0.582, None),
    (-17.618, 0.527, (1.7552, 27.51)),  # 25
    (-66.5989, 1.973, None),
    (21.6119, 1.45, (1.62299, 58.16)),
    (INF, 5.595, None),
    (INF, 21.707, (1.51633, 64.14)),
    (INF, 0.93, (1.50847, 61.19)),  # 30
    (INF, 0.000202, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541743B2/example-15")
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
