"""US9042038B2/embodiment-2: telephoto lens, 13 elements, 391.997 mm, f/4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 391.997 / 4.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (448.071, 10.0, (1.48749, 70.44)),  # 1
    (-448.071, 0.1, None),
    (101.447, 19.3, (1.497, 81.61)),
    (-292.79, 0.143, None),
    (-320.628, 5.3, (1.7725, 49.62)),  # 5
    (541.76, 49.323, None),
    (92.091, 2.5, (1.6968, 55.46)),
    (45.748, 17.3, (1.497, 81.61)),
    (529.597, 4.502738, None),
    (443.518, 4.53, (1.84666, 23.78)),  # 10
    (-152.131, 1.5, (1.83481, 42.72)),
    (85.162, 39.626478, None),
    (INF, 3.85, None),  # 13: stop
    (34.823, 8.0, (1.56883, 56.04)),
    (448.071, 2.0, (1.84666, 23.78)),  # 15
    (35.837, 4.24, None),
    (138.726, 5.3, (1.5168, 64.2)),
    (-138.726, 3.018, None),
    (-126.198, 3.81, (1.84666, 23.78)),
    (-32.485, 1.0, (1.7495, 35.04)),  # 20
    (59.13, 20.759, None),
    (87.561, 6.0, (1.84666, 23.78)),
    (-1000.0, 92.697846, None),
    (INF, 4.0, (1.5168, 64.2)),
    (INF, 0.99578, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042038B2/embodiment-2")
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
