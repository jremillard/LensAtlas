"""US8493664B2/example-6: camera lens, 14 elements, 59.99 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 59.99 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.6392, 2.0, (1.883, 40.77)),  # 1
    (24.1735, 4.5, None),
    (107.0994, 3.2, (1.83481, 42.72)),
    (-118.9379, 0.1, None),
    (23.9586, 2.2, (1.48749, 70.24)),  # 5
    (22.1799, 1.7, None),
    (43.401, 3.5, (1.56384, 60.69)),
    (-804.1163, 3.53723, None),
    (-81.7637, 1.6, (1.883, 40.77)),
    (49.2732, 3.4322, None),  # 10
    (-35.4331, 2.1, (1.72, 43.69)),
    (32.3118, 8.0, (1.883, 40.77)),
    (-30.39, 12.82448, None),
    (INF, 21.64645, None),  # 14: stop
    (69.6837, 4.5, (1.497, 81.61)),  # 15
    (-45.6572, 0.1, None),
    (63.7316, 5.3, (1.48749, 70.24)),
    (-33.6688, 1.6, (1.84666, 23.78)),
    (-91.3448, 3.17811, None),
    (661.9601, 4.5, (1.84666, 23.78)),  # 20
    (-27.3275, 1.8, (1.7552, 27.51)),
    (36.2356, 2.6, None),
    (-215.2877, 2.8, (1.84666, 23.78)),
    (-38.5091, 0.9, None),
    (-28.6608, 1.5, (1.755, 52.32)),  # 25
    (-121.5032, 39.9, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8493664B2/example-6")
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
