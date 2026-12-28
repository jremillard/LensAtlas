"""US4848883A/example-4: telephoto lens, 17 elements, 600 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27
EPD = 600 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (142.892, 14.0, (1.48749, 70.2)),  # 1
    (889.737, 0.5, None),
    (321.865, 5.6, (1.68893, 31.1)),
    (155.622, 2.4, None),
    (137.792, 13.1, (1.497, 81.6)),  # 5
    (2243.061, 67.9, None),
    (-282.635, 4.2, (1.7725, 49.6)),
    (140.358, 3.5, None),
    (216.567, 8.0, (1.68893, 31.1)),
    (-1022.29, 34.78, None),  # 10
    (-493.685, 6.8, (1.497, 81.6)),
    (-152.657, 0.1, None),
    (96.269, 9.7, (1.497, 81.6)),
    (3071.999, 2.1, None),
    (-340.351, 3.6, (1.68893, 31.1)),  # 15
    (3882.868, 39.95, None),
    (-5180.327, 5.4, (1.80518, 25.4)),
    (-64.294, 2.3, (1.6968, 55.5)),
    (74.441, 4.8, None),
    (-67.581, 2.1, (1.72916, 54.7)),  # 20
    (6659.197, 0.98, None),
    (155.984, 8.2, (1.48749, 70.2)),
    (-46.078, 2.4, (1.68893, 31.1)),
    (-89.421, 29.13, None),
    (66.696, 4.7, (1.497, 81.6)),  # 25
    (167.342, 7.0, None),
    (INF, 78.92, None),  # 27: stop
    (78.159, 4.8, (1.61484, 51.2)),
    (-191.355, 8.0, None),
    (-62.59, 1.8, (1.79952, 42.2)),  # 30
    (63.565, 0.3, None),
    (55.289, 5.0, (1.62588, 35.7)),
    (2697.022, 87.2975, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4848883A/example-4")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
