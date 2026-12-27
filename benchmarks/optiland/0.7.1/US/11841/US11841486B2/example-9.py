"""US11841486B2/example-9: camera lens, 12 elements, 51.018 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 51.018 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-193.76114, 2.4, (1.5476, 46.08)),  # 1
    (75.97796, 9.081, None),
    (189.01581, 10.0, (1.497, 81.61)),
    (-105.13621, 1.01, None),
    (56.49917, 5.721, (1.92119, 23.96)),  # 5
    (104.36406, 0.2, None),
    (43.70727, 10.385, (1.497, 81.61)),
    (340.80096, 0.2, None),
    (32.58246, 9.094, (1.75819, 43.78)),
    (73.72282, 1.5, (1.78472, 25.68)),  # 10
    (32.68245, 2.542, None),
    (61.75401, 1.5, (1.89286, 20.36)),
    (22.414, 7.0, None),
    (INF, 11.0, None),  # 14: stop
    (-16.41866, 2.693, (1.68948, 31.02)),  # 15
    (-22.85517, 0.2, None),
    (45.64284, 6.105, (1.883, 39.22)),
    (-33.87303, 1.11, (1.68877, 30.8)),
    (33.14697, 1.132, None),
    (52.16226, 8.77, (1.883, 39.22)),  # 20
    (-21.4405, 1.21, (1.59203, 38.8)),
    (-202.15701, 15.401, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, 2.5050662e-05, 1.6399123e-05, -2.7037336e-06, 2.2716407e-08, 7.0481328e-08, -7.0934969e-09, -9.1743883e-10, 1.7293397e-10, 5.1834973e-12, -2.1727289e-12, 1.7187231e-14, 1.5404695e-14, -4.2947569e-16, -5.8157492e-17, 2.3258567e-18, 9.0773374e-20, -4.3526649e-21),
    16: (0.0, 2.1927553e-05, 1.6962214e-05, -3.5614573e-06, 1.6637583e-07, 7.6462842e-08, -1.1129036e-08, -5.7804163e-10, 1.9360903e-10, -1.4806257e-12, -1.7572338e-12, 5.7682678e-14, 9.0145899e-15, -4.1936383e-16, -2.4764768e-17, 1.3542989e-18, 2.8368189e-20, -1.6904315e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
