"""US9851529B2/example-4: camera lens, 15 elements, 1 mm, f/1.9. Optiland 0.7.1.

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
    (3.30522, 0.1533, (1.83481, 42.73)),  # 1
    (-67.62341, 0.0069, None),
    (1.57915, 0.0759, (1.497, 81.54)),
    (0.69094, 0.331, None),
    (-2.21624, 0.0517, (1.84661, 23.78)),  # 5
    (1.22421, 0.3348, None),
    (-2.59974, 0.2276, (1.90366, 31.32)),
    (-1.49813, 0.147, None),
    (1.45145, 0.1896, (1.90366, 31.32)),
    (-82.65258, 0.2004, None),  # 10
    (-11.90692, 0.0517, (1.57501, 41.5)),
    (1.88873, 0.1348, None),
    (-1.28411, 0.0517, (1.84666, 23.78)),
    (-3.59597, 0.1039, (1.497, 81.54)),
    (-1.68311, 0.0069, None),  # 15
    (-11.24043, 0.1, (1.84661, 23.78)),
    (-1.70877, 0.0793, None),
    (INF, 0.2299, None),  # 18: stop
    (3.05158, 0.0888, (1.804, 46.57)),
    (-14.43568, 0.2338, None),  # 20
    (10.92975, 0.0414, (1.62588, 35.7)),
    (1.16199, 0.0493, None),
    (3.37669, 0.3276, (1.497, 81.54)),
    (-0.65083, 0.0864, (1.84661, 23.78)),
    (-1.41048, 0.0069, None),  # 25
    (-11.91561, 0.0833, (1.66672, 48.32)),
    (-3.29631, 0.3673, None),
    (145.83132, 0.1584, (1.58913, 61.14)),
    (-1.51938, 0.8768, None),
    (INF, 0.0793, (1.51633, 64.14)),  # 30
    (INF, 0.2759, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9851529B2/example-4")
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
