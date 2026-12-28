"""US3862794A/embodiment-2: camera lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (152.802, 15.74, (1.64, 60.3)),  # 1
    (651.702, 0.53, None),
    (184.493, 5.0, (1.50378, 66.8)),
    (43.128, 13.3, None),
    (80.507, 7.31, (1.50378, 66.8)),  # 5
    (55.504, 27.73, None),
    (329.365, 3.72, (1.50378, 66.8)),
    (67.631, 31.6, (1.72, 46)),
    (INF, 3.571, None),
    (INF, 10.189, None),  # 10: stop
    (3194.398, 21.77, (1.788, 47.5)),
    (-82.032, 4.58, None),
    (-75.997, 3.79, (1.76182, 26.6)),
    (223.486, 6.63, None),
    (-233.989, 10.43, (1.6968, 55.6)),  # 15
    (-74.255, 0.53, None),
    (447.901, 10.64, (1.6968, 55.6)),
    (-187.702, 134.5733, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3862794A/embodiment-2")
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
