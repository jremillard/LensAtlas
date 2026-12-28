"""US6052235A/embodiment-6: camera lens, 13 elements, 82.43 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 82.43 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.17, 6.32, (1.48749, 70.2)),  # 1
    (-624.975, 0.15, None),
    (98.5, 2.5, (1.80518, 25.4)),
    (65, 0.41, None),
    (68.597, 7.22, (1.48749, 70.2)),  # 5
    (413.302, 4.9, None),
    (-1590, 1.6, (1.757, 47.8)),
    (19.92, 5.18, (1.84666, 23.9)),
    (55.762, 3.15, None),
    (-48.094, 1.4, (1.83481, 42.7)),  # 10
    (238.573, 24.29, None),
    (INF, 0.6, None),  # 12: stop
    (161.88, 3.41, (1.72, 43.7)),
    (-81.843, 0.1, None),
    (41.189, 4.27, (1.48749, 70.2)),  # 15
    (-460.253, 6.99, None),
    (48.28, 4.9, (1.48749, 70.2)),
    (-48.28, 1.4, (1.80518, 25.4)),
    (77, 27.0, None),
    (76.7, 3.66, (1.51633, 64.1)),  # 20
    (-76.7, 17.72, None),
    (-26.946, 1.5, (1.7725, 49.6)),
    (50.845, 4.87, (1.78472, 25.7)),
    (-74.42, 38.972, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6052235A/embodiment-6")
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
