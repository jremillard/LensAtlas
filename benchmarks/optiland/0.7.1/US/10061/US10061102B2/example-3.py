"""US10061102B2/example-3: camera lens, 11 elements, 34.983 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 34.983 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.87887, 4.708, (1.72916, 54.68)),  # 1
    (-189.08193, 4.27, None),
    (1216.27724, 0.75, (1.80518, 25.42)),
    (18.2688, 2.496, None),
    (51.00407, 1.846, (1.95906, 17.47)),  # 5
    (127.96618, 0.1, None),
    (16.32202, 5.081, (1.95906, 17.47)),
    (16.63075, 5.447, None),
    (-15.72113, 0.75, (1.95906, 17.47)),
    (285.65226, 2.393, None),  # 10
    (INF, 2.0, None),  # 11: stop
    (-174.50241, 6.212, (1.6516, 58.55)),
    (-25.93156, 0.1, None),
    (-67.85766, 3.724, (1.95906, 17.47)),
    (-26.57797, 6.585, None),  # 15
    (30.11319, 7.556, (1.497, 81.61)),
    (-33.32285, 0.75, (1.80518, 25.42)),
    (-111.04746, 19.996, None),
    (33.34834, 3.253, (1.84666, 23.78)),
    (14.34535, 6.033, (1.497, 81.54)),  # 20
    (-314.35935, 2.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 13.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10061102B2/example-3")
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
