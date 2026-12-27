"""US9042038B2/embodiment-4: telephoto lens, 16 elements, 392.075 mm, f/4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 392.075 / 4.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (460.0, 10.0, (1.48749, 70.44)),  # 1
    (-460.0, 0.2, None),
    (91.112, 16.0, (1.497, 81.61)),
    (400.0, 24.205, None),
    (125.561, 2.54, (1.6968, 55.46)),  # 5
    (45.8, 19.0, (1.497, 81.61)),
    (INF, 3.1, None),
    (-181.352, 3.0, (1.83481, 42.72)),
    (131.177, 3.856, None),
    (121.917, 5.0, (1.72825, 28.32)),  # 10
    (181.352, 1.0, None),
    (181.352, 11.0, (1.497, 81.61)),
    (-131.177, 11.680434, None),
    (INF, 2.4, (1.48749, 70.44)),
    (91.112, 74.620935, None),  # 15
    (INF, 3.0, None),  # 16: stop
    (121.917, 6.0, (1.72342, 37.99)),
    (-52.37, 1.5, (1.76182, 26.61)),
    (-692.229, 4.78, None),
    (125.561, 4.0, (1.84666, 23.78)),  # 20
    (-66.522, 1.0, (1.6968, 55.46)),
    (31.206, 4.5, None),
    (-52.37, 1.0, (1.6968, 55.46)),
    (205.584, 8.793, None),
    (66.522, 7.0, (1.54814, 45.82)),  # 25
    (-66.522, 3.809, None),
    (96.042, 9.5, (1.58144, 40.89)),
    (-41.103, 1.5, (1.84666, 23.78)),
    (-400.0, 70.516, None),
    (INF, 2.0, (1.5168, 64.2)),  # 30
    (INF, 0.973641, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042038B2/embodiment-4")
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
