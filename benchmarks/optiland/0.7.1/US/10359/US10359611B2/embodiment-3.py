"""US10359611B2/embodiment-3: telephoto lens, 27 elements, 153.821 mm, f/4.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 153.821 / 4.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (297.9129, 2.83, (1.834, 37.34)),  # 1
    (135.0384, 0.02, (1.56732, 42.84)),
    (135.0384, 9.3, (1.497, 81.61)),
    (-4966.1736, 0.3, None),
    (146.0473, 8.5, (1.497, 81.61)),  # 5
    (-1305.5193, 64.9509, None),
    (213.6104, 4.2002, (1.80518, 25.46)),
    (-62.5956, 0.01, (1.56732, 42.84)),
    (-62.5956, 1.57, (1.74645, 49.97)),
    (144.9586, 3.29, None),  # 10
    (-612.2359, 1.45, (1.83404, 40.21)),
    (48.5752, 0.01, (1.56732, 42.84)),
    (48.5752, 3.21, (1.80518, 25.46)),
    (152.1415, 2.45, None),
    (-71.1073, 1.42, (1.90366, 31.31)),  # 15
    (2627.1686, 29.9346, None),
    (97.4108, 3.9312, (1.497, 81.61)),
    (-83.4307, 0.2, None),
    (126.7004, 3.1209, (1.48749, 70.44)),
    (-143.7416, 0.2, None),  # 20
    (69.453, 4.8712, (1.48749, 70.44)),
    (-68.6082, 0.01, (1.56732, 42.84)),
    (-68.6082, 1.42, (1.90366, 31.31)),
    (-2644.7437, 12.05, None),
    (-271.305, 1.25, (1.82533, 40.81)),  # 25
    (28.0112, 0.01, (1.56732, 42.84)),
    (28.0112, 3.95, (1.89851, 30.99)),
    (101.7617, 4.4401, None),
    (INF, 27.7446, None),  # 29: stop
    (89.3134, 3.79, (1.52994, 52.35)),  # 30
    (-63.6313, 0.2, None),
    (36.8157, 5.1142, (1.5017, 69.4)),
    (-56.381, 0.01, (1.56732, 42.84)),
    (-56.381, 1.32, (1.90366, 31.31)),
    (1002.592, 0.0, None),  # 35
    (INF, 9.7788, None),
    (101.3957, 1.25, (1.81828, 43.28)),
    (23.0588, 5.92, None),
    (-51.445, 1.4, (1.48749, 70.44)),
    (26.1939, 0.01, (1.56732, 42.84)),  # 40
    (26.1939, 5.4332, (1.72579, 34.7)),
    (-206.0292, 51.33, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10359611B2/embodiment-3")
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
