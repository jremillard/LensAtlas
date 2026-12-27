"""US10061102B2/example-2: camera lens, 10 elements, 34.973 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 34.973 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (354.85779, 4.527, (1.72916, 54.68)),  # 1
    (-121.60188, 22.431, None),
    (-37.65443, 0.75, (1.516, 52)),
    (21.19558, 5.359, None),
    (88.3511, 3.88, (1.7374, 29.3)),  # 5
    (-509.17472, 7.054, None),
    (INF, 6.824, None),  # 7: stop
    (-16.10327, 0.75, (1.93878, 18.06)),
    (-52.31776, 0.1, None),
    (-65.61344, 6.132, (1.6516, 58.55)),  # 10
    (-19.60151, 0.1, None),
    (-114.81816, 4.946, (2.00001, 15.11)),
    (-35.85072, 9.176, None),
    (71.31716, 7.844, (1.497, 81.61)),
    (-39.64674, 0.75, (1.80518, 25.42)),  # 15
    (-112.87567, 11.732, None),
    (44.74682, 0.75, (1.84666, 23.78)),
    (27.99472, 12.031, (1.497, 81.54)),
    (-130.67553, 4.1, None),
    (INF, 1.431, (1.94732, 33.27)),  # 20
    (INF, 29.499, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10061102B2/example-2")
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
