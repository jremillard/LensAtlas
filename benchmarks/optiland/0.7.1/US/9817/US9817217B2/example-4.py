"""US9817217B2/example-4: camera lens, 6 elements, 5.54 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.54 / 1.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (-31.099, 0.8, (1.51633, 64.14)),  # 1
    (6.709, 0.89, None),
    (10.603, 1.61, (1.92286, 18.9)),
    (200.0, 2.58, None),
    (INF, 0.91, None),  # 5: stop
    (-4.207, 1.28, (1.84666, 23.78)),
    (9.953, 2.24, (1.741, 52.64)),
    (-6.141, 0.15, None),
    (27.966, 1.92, (1.7725, 49.6)),
    (-12.485, 0.15, None),  # 10
    (8.631, 2.0, (1.804, 46.58)),
    (18.321, 1.0, None),
    (INF, 0.3, (1.54437, 70.71)),
    (INF, 4.8, None),
    (INF, 0.4, (1.5068, 46.07)),  # 15
    (INF, 0.996803, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9817217B2/example-4")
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
