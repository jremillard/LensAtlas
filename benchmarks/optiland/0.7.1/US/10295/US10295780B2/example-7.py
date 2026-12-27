"""US10295780B2/example-7: telephoto lens, 15 elements, 77.72 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 77.72 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (148.0803, 4.03, (1.72, 43.69)),  # 1
    (-112.1842, 0.1, None),
    (38.7577, 3.96, (1.618, 63.33)),
    (282.872, 1.0, None),
    (-288.658, 1.1, (1.80518, 25.42)),  # 5
    (25.6398, 2.37, None),
    (27.9652, 4.45, (1.8515, 40.78)),
    (515.5395, 2.57, None),
    (-413.1115, 0.92, (1.58144, 40.75)),
    (24.2048, 2.83, None),  # 10
    (-2515.9481, 0.89, (1.7495, 35.33)),
    (22.4465, 3.42, (2.00272, 19.32)),
    (75.6665, 18.89, None),
    (INF, 20.83, None),  # 14: stop
    (130.8126, 3.9, (1.43875, 94.94)),  # 15
    (-38.184, 0.3, None),
    (38.6845, 5.5, (1.53775, 74.7)),
    (-28.9788, 1.1, (1.72825, 28.46)),
    (-83.6621, 6.54, None),
    (-85.22, 3.65, (1.92119, 23.96)),  # 20
    (-20.886, 0.96, (1.804, 46.58)),
    (26.4316, 4.0, None),
    (34.8, 5.47, (1.85025, 30.05)),
    (-46.3001, 0.5, None),
    (-48.398, 3.1, (1.83481, 42.72)),  # 25
    (-25.6673, 1.0, (1.92286, 20.88)),
    (108.9604, 26.55, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295780B2/example-7")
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
