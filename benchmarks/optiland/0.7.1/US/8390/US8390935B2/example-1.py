"""US8390935B2/example-1: projection lens, 16 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.5381, 0.3213, (1.7725, 49.6)),  # 1
    (59.5567, 0.049, None),
    (6.2339, 0.1836, (1.497, 81.5)),
    (2.0225, 0.7804, None),
    (INF, 0.1714, (1.497, 81.5)),  # 5
    (2.608, 0.7031, None),
    (-6.7557, 0.1469, (1.618, 63.3)),
    (5.3815, 0.8486, None),
    (-6.9325, 0.3401, (1.64769, 33.8)),
    (-3.046, 0.0163, None),  # 10
    (2.4849, 0.5016, (1.48749, 70.2)),
    (10.3946, 0.8978, None),
    (10.5436, 0.1347, (1.80518, 25.4)),
    (3.0723, 2.6445, None),
    (5.7739, 0.1428, (1.6968, 55.5)),  # 15
    (2.3754, 0.1224, None),
    (2.6514, 0.4681, (1.64769, 33.8)),
    (-5.2899, 0.8825, None),
    (-4.9453, 0.1428, (1.80518, 25.4)),
    (-78.9388, 1.508, None),  # 20
    (7.4913, 0.2804, (1.497, 81.5)),
    (-5.6196, 0.1065, None),
    (INF, 0.9465, None),  # 23: stop
    (2.2846, 0.0816, (1.48749, 70.2)),
    (1.7596, 0.5367, None),  # 25
    (-1.6999, 0.0837, (1.83481, 42.7)),
    (8.6887, 0.0408, None),
    (INF, 0.3478, (1.497, 81.5)),
    (-1.8639, 0.0163, None),
    (5.8284, 0.4967, (1.497, 81.5)),  # 30
    (-2.1502, 0.0163, None),
    (3.4428, 0.3284, (1.497, 81.5)),
    (-18.4259, 1.0722, None),
    (INF, 3.3, (1.51633, 64.1)),
    (INF, 0.0002, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8390935B2/example-1")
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
