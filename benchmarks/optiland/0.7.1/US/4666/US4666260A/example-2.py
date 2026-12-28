"""US4666260A/example-2: telephoto lens, 10 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 200 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.377, 5.0, (1.48749, 70.1)),  # 1
    (336.126, 0.5, None),
    (54.902, 9.41, (1.497, 81.6)),
    (1688.359, 0.5, None),
    (42.87, 6.82, (1.497, 81.6)),  # 5
    (88.834, 2.87, None),
    (151.135, 2.8, (1.58921, 41.1)),
    (30.207, 10.12, None),
    (-67.785, 2.5, (1.63636, 35.4)),  # 9: stop
    (-507.714, 3.44, (1.7725, 49.7)),  # 10
    (-106.866, 0.2, None),
    (126.104, 3.67, (1.7725, 49.7)),
    (-1147.187, 7.38, None),
    (-225.398, 2.83, (1.80518, 25.4)),
    (-69.096, 0.1, None),  # 15
    (-81.029, 5.5, (1.7725, 49.7)),
    (51.45, 40.65, None),
    (86.766, 5.0, (1.51633, 64.1)),
    (-378.356, 75.9061, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4666260A/example-2")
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
