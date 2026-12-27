"""US9201213B2/example-2: telephoto lens, 11 elements, 1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7443773, 0.02199, (1.60342, 38.03)),  # 1
    (0.7174787, 0.12665, None),
    (0.688239, 0.077, (1.801, 34.97)),
    (3.5629482, 0.05498, None),
    (0.407025, 0.16518, (1.497, 81.54)),  # 5
    (-4.358997, 0.0224, None),
    (-3.1771794, 0.02199, (1.54814, 45.79)),
    (0.2862833, 0.15395, None),
    (-0.429282, 0.02199, (1.51633, 64.14)),
    (0.3385717, 0.12646, (1.497, 81.54)),  # 10
    (-0.4963717, 0.03299, None),
    (INF, 0.18347, None),  # 12: stop
    (0.5232582, 0.05498, (1.497, 81.54)),
    (10.901902, 0.03503, None),
    (0.5879067, 0.06598, (1.58913, 61.14)),  # 15
    (-0.659725, 0.01649, (1.68893, 31.07)),
    (0.438805, 0.16903, None),
    (0.7018087, 0.11291, (1.8, 29.84)),
    (-0.678683, 0.06115, None),
    (-0.4944473, 0.03299, (1.58144, 40.75)),  # 20
    (1.2213061, 0.05498, None),
    (INF, 0.02529, (1.51632, 64)),
    (INF, 0.26283, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201213B2/example-2")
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
