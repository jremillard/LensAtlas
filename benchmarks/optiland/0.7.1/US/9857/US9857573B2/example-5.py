"""US9857573B2/example-5: telephoto lens, 21 elements, 102.913 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 102.913 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (246.81462, 2.22, (1.83481, 42.72)),  # 1
    (107.73783, 8.041, (1.497, 81.54)),
    (-1178.90109, 0.15, None),
    (100.44029, 7.588, (1.43875, 94.94)),
    (8727.25727, 49.84, None),  # 5
    (3024.98867, 3.778, (1.6228, 57.05)),
    (-45.65466, 1.0, (1.71299, 53.87)),
    (-116.96443, 2.3, None),
    (-238.80952, 1.01, (1.72916, 54.68)),
    (23.51336, 3.723, (1.78472, 25.68)),  # 10
    (55.9483, 2.57, None),
    (-68.95561, 1.0, (1.816, 46.62)),
    (274.76383, 30.478, None),
    (81.5129, 4.68, (1.6968, 55.53)),
    (-51.95789, 0.15, None),  # 15
    (37.4519, 6.447, (1.497, 81.54)),
    (-35.34266, 1.0, (1.90043, 37.37)),
    (95.27503, 2.0, None),
    (30.80965, 6.418, (1.65412, 39.68)),
    (-29.75104, 1.0, (1.56732, 42.82)),  # 20
    (21.59194, 2.62, None),
    (INF, 9.119, None),  # 22: stop
    (43.75714, 4.404, (1.53775, 74.7)),
    (-56.69385, 0.264, None),
    (-40.80586, 1.0, (1.834, 37.16)),  # 25
    (1196.794, 0.15, None),
    (46.19305, 1.01, (1.6968, 55.53)),
    (21.65972, 4.255, (1.51742, 52.43)),
    (-39.14434, 7.515, None),
    (168.89036, 1.0, (1.618, 63.33)),  # 30
    (18.06237, 1.718, None),
    (74.24649, 1.01, (1.497, 81.54)),
    (14.51063, 3.101, (1.697, 48.52)),
    (31.80102, 5.566, None),
    (-250.02232, 3.0, (1.58144, 40.75)),  # 35
    (-49.91039, 35.737, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-5")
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
