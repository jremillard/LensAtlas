"""US10401593B2/example-6: camera lens, 9 elements, 16.431 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.431 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.97894, 2.625, (1.755, 52.32)),  # 1
    (12.82399, 2.754, None),
    (INF, 2.3, (1.51742, 52.43)),
    (13.39073, 5.269, None),
    (25.27066, 4.5, (1.816, 46.62)),  # 5
    (-14.39894, 2.46, (1.57489, 40.96)),
    (-108.94931, 8.5, None),
    (INF, 1.0, None),  # 8: stop
    (11.65838, 3.9, (1.83189, 44.81)),
    (49.28826, 0.5, None),  # 10
    (INF, 1.0, (1.69953, 30.03)),
    (9.32185, 1.95, None),
    (INF, 5.055, (1.72095, 55.45)),
    (-8.1, 1.838, (2.00069, 25.46)),
    (-18.31879, 1.147, None),  # 15
    (59.37308, 2.3, (1.95375, 32.32)),
    (-59.37308, 5.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 8.175, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-6")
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
