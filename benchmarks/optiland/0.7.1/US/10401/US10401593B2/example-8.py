"""US10401593B2/example-8: camera lens, 9 elements, 16.133 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.133 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.63461, 3.2, (1.51823, 58.9)),  # 1
    (12.78892, 2.55, None),
    (INF, 2.3, (1.51742, 52.43)),
    (12.86389, 5.555, None),
    (26.84115, 4.5, (1.83481, 42.72)),  # 5
    (-12.93232, 1.589, (1.6398, 34.47)),
    (-78.66091, 8.5, None),
    (INF, 0.692, None),  # 8: stop
    (12.01785, 4.2, (1.8515, 40.78)),
    (72.12516, 0.34, None),  # 10
    (INF, 1.591, (1.76182, 26.52)),
    (9.28562, 1.95, None),
    (448.97458, 5.311, (1.6516, 58.55)),
    (-8.05, 1.493, (2.00069, 25.46)),
    (-16.93773, 1.529, None),  # 15
    (51.31113, 2.9, (1.95375, 32.32)),
    (-51.31113, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 6.857, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-8")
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
