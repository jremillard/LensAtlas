"""US11042013B2/example-5: telephoto lens, 7 elements, 31.3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 303.0
STOP = 5
EPD = 31.3 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-500.0, 6.0, (1.8044, 39.59)),  # 1
    (-55.42, 11.58, None),
    (-21.67, 9.5, (1.51633, 64.14)),
    (7232.91, 0.8, None),
    (INF, 1.62, None),  # 5: stop
    (-25.67, 2.87, (1.54814, 45.78)),
    (21.08, 2.25, None),
    (29.89, 7.78, (1.6516, 58.55)),
    (-22.33, 8.79, None),
    (28.32, 8.0, (1.64, 60.08)),  # 10
    (-32.4, 1.09, None),
    (-24.53, 9.5, (1.6727, 32.1)),
    (21.61, 4.22, None),
    (34.87, 7.11, (1.804, 46.58)),
    (-49.15, 1.39, None),  # 15
    (INF, 20.0, (1.58913, 61.14)),
    (INF, 6.0, None),
    (INF, 1.1, (1.51823, 58.9)),
    (INF, 3.95, None),
    (INF, 0.041122, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11042013B2/example-5")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
