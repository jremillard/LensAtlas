"""US9638891B2/example-8: camera lens, 8 elements, 12.013 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 12.013 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (140.12024, 2.393, (1.51633, 64.14)),  # 1
    (-34.52595, 0.1, None),
    (9.57591, 2.13, (1.48749, 70.24)),
    (5.97897, 5.02, None),
    (-7.21336, 3.227, (1.52249, 59.83)),  # 5
    (17.11519, 0.958, None),
    (-136.87545, 2.174, (1.7725, 49.6)),
    (-12.8832, 1.5, None),
    (INF, 1.766, None),  # 9: stop
    (52.27022, 3.287, (1.62041, 60.29)),  # 10
    (-9.15815, 3.8, (1.69895, 30.13)),
    (-13.59572, 0.1, None),
    (16.41569, 2.577, (1.80518, 25.42)),
    (8.51109, 4.5, (1.497, 81.54)),
    (-62.21834, 5.0, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 7.66, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-8")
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
