"""US9042038B2/embodiment-1: telephoto lens, 16 elements, 391.976 mm, f/4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 391.976 / 4.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (467.108, 10.0, (1.48749, 70.44)),  # 1
    (-467.108, 0.2, None),
    (90.944, 17.0, (1.497, 81.61)),
    (395.623, 23.311, None),
    (125.561, 2.54, (1.6968, 55.46)),  # 5
    (45.8, 19.0, (1.497, 81.61)),
    (INF, 3.5, None),
    (-182.993, 3.0, (1.83481, 42.72)),
    (130.744, 3.918, None),
    (120.895, 5.0, (1.72825, 28.32)),  # 10
    (180.606, 1.0, None),
    (180.606, 11.0, (1.497, 81.61)),
    (-132.794, 11.75014, None),
    (INF, 2.4, (1.48749, 70.44)),
    (88.416, 76.424019, None),  # 15
    (INF, 2.0, None),  # 16: stop
    (106.016, 6.0, (1.70154, 41.15)),
    (-55.84, 1.5, (1.76182, 26.61)),
    (-711.3, 3.306, None),
    (121.063, 4.0, (1.84666, 23.78)),  # 20
    (-70.819, 1.0, (1.6779, 55.52)),
    (31.549, 4.5, None),
    (-53.211, 1.0, (1.6968, 55.46)),
    (185.513, 9.236, None),
    (66.705, 7.0, (1.58144, 40.89)),  # 25
    (-66.705, 3.504, None),
    (125.27, 9.5, (1.58144, 40.89)),
    (-38.741, 1.5, (1.84666, 23.78)),
    (-400.0, 72.910797, None),
    (INF, 2.0, (1.5168, 64.2)),  # 30
    (INF, 0.976265, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042038B2/embodiment-1")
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
