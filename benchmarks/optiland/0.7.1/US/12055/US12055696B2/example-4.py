"""US12055696B2/example-4: camera lens, 8 elements, 0.188 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 20.0
STOP = 12
EPD = 0.188 / 3.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.3729, 0.351, (1.883, 40.76)),  # 1
    (7.1077, 2.805, None),
    (6.4585, 0.283, (1.883, 40.76)),
    (3.5804, 2.311, None),
    (5.3734, 0.3, (1.883, 40.76)),  # 5
    (1.5445, 1.8, None),
    (-25.0294, 1.312, (1.90781, 19.55)),
    (-1.3892, 0.3, (2.0048, 27.95)),
    (1.3892, 1.305, None),
    (2.0155, 1.071, (1.93376, 33.84)),  # 10
    (-20.1876, 0.341, None),
    (INF, 0.105, None),  # 12: stop
    (1.3475, 1.208, (1.7721, 45.23)),
    (-0.5061, 0.643, (1.95906, 17.47)),
    (-1.7832, 0.393, None),  # 15
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12055696B2/example-4")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
