"""US9389400B2/example-10: camera lens, 24 elements, 51.519 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 51.519 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (206.183, 2.39, (1.801, 34.97)),  # 1
    (77.37033, 7.85, (1.43875, 94.94)),
    (-468.12933, 0.2, None),
    (68.18946, 6.6, (1.43875, 94.94)),
    (665.76128, 0.2, None),  # 5
    (75.70042, 4.95, (1.497, 81.54)),
    (318.83987, 1.279, None),
    (97.24407, 5.71, (1.72047, 34.71)),
    (-43.72645, 1.55, (1.6223, 53.17)),
    (24.36854, 5.706, None),  # 10
    (-73.08228, 1.26, (1.497, 81.54)),
    (25.31089, 4.204, (1.84661, 23.88)),
    (107.97061, 2.799, None),
    (-30.56048, 1.25, (1.91082, 35.25)),
    (253.08206, 11.721, None),  # 15
    (-16125.23228, 2.95, (1.801, 34.97)),
    (-40.12049, 0.1, None),
    (80.78359, 4.31, (1.59282, 68.62)),
    (-40.99835, 1.15, (1.84666, 23.78)),
    (-145.20798, 7.757, None),  # 20
    (-92.18977, 1.5, (1.8, 29.84)),
    (-254.53436, 23.835, None),
    (INF, 1.3, None),  # 23: stop
    (27.68095, 7.001, (1.497, 81.54)),
    (-56.35341, 0.15, None),  # 25
    (32.42093, 2.55, (1.65412, 39.68)),
    (119.28847, 1.61, None),
    (-55.80214, 1.21, (1.90366, 31.31)),
    (23.16845, 6.126, (1.497, 81.54)),
    (-90.54469, 2.5, None),  # 30
    (590.71987, 3.771, (1.80518, 25.42)),
    (-24.23391, 0.95, (1.58913, 61.13)),
    (37.50164, 3.358, None),
    (-43.90672, 1.05, (1.801, 34.97)),
    (57.93149, 4.715, None),  # 35
    (51.33459, 5.893, (1.8, 29.84)),
    (-38.45068, 1.953, None),
    (50.11025, 7.136, (1.48749, 70.24)),
    (-28.43175, 1.31, (1.80518, 25.42)),
    (-83.91857, 4.329, None),  # 40
    (-26.9901, 1.31, (1.91082, 35.25)),
    (-47.11637, 24.016, None),
    (INF, 2.85, (1.51633, 64.14)),
    (INF, 1.997111, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389400B2/example-10")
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
