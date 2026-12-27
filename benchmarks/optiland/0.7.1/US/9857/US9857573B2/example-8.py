"""US9857573B2/example-8: telephoto lens, 21 elements, 144.115 mm, f/4.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 144.115 / 4.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (212.35539, 2.22, (1.816, 46.62)),  # 1
    (95.18081, 8.438, (1.497, 81.54)),
    (-5352.69979, 0.1, None),
    (97.19575, 7.794, (1.497, 81.54)),
    (3569.72565, 67.325, None),  # 5
    (-1035.11505, 3.647, (1.738, 32.26)),
    (-43.87339, 1.0, (1.801, 34.97)),
    (-192.33037, 1.0, None),
    (-798.53909, 1.01, (1.72916, 54.68)),
    (25.08611, 3.212, (1.80518, 25.42)),  # 10
    (47.70304, 2.731, None),
    (-77.4338, 1.0, (1.91082, 35.25)),
    (406.69358, 16.789, None),
    (95.54044, 4.039, (1.497, 81.54)),
    (-60.88528, 0.1, None),  # 15
    (54.73332, 3.551, (1.58144, 40.75)),
    (-222.60779, 0.1, None),
    (29.15355, 5.233, (1.497, 81.54)),
    (-84.20866, 1.0, (1.9165, 31.6)),
    (31.50556, 0.25, None),  # 20
    (22.36049, 5.25, (1.717, 47.93)),
    (-70.12504, 1.0, (1.6516, 58.55)),
    (19.36813, 2.705, None),
    (INF, 7.697, None),  # 24: stop
    (35.91871, 2.799, (1.51742, 52.43)),  # 25
    (156.71491, 1.0, None),
    (86.24955, 3.482, (1.51742, 52.43)),
    (-29.49271, 1.0, (1.61405, 54.99)),
    (-110.87437, 12.949, None),
    (228.50744, 1.0, (1.755, 52.32)),  # 30
    (21.26842, 2.6, None),
    (64.84575, 1.01, (1.618, 63.33)),
    (16.32979, 3.042, (1.804, 46.58)),
    (34.0417, 7.996, None),
    (423.6305, 4.553, (1.788, 47.37)),  # 35
    (-54.10936, 28.165, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-8")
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
