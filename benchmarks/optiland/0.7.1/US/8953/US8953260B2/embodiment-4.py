"""US8953260B2/embodiment-4: camera lens, 7 elements, 43.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 43.8 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.929, 1.0, (1.806099, 33.3)),  # 1
    (21.582, 5.78, (1.72916, 54.7)),
    (-104.298, 0.1, None),
    (22.213, 3.03, (1.8042, 46.5)),
    (36.887, 3.86, None),  # 5
    (-81.867, 1.0, (1.534463, 65.2)),
    (19.742, 7.03, None),
    (INF, 9.49, None),  # 8: stop
    (350.0, 3.13, (1.7725, 49.6)),
    (-36.069, 4.45, None),  # 10
    (28.13, 4.47, (1.83481, 42.7)),
    (-52.565, 1.22, None),
    (-42.536, 1.0, (1.784719, 25.7)),
    (25.5, 21.34, None),
    (INF, 2.0, (1.516798, 64.2)),  # 15
    (INF, 0.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8953260B2/embodiment-4")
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
