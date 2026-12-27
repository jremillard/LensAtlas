"""US7643228B2/embodiment-6: telephoto lens, 16 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 294 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (157.37, 8.97, (1.5163, 64.1)),  # 1
    (-204.567, 0.76, (1.6356, 22.7)),
    (-168.921, 0.15, None),
    (96.414, 8.62, (1.5638, 60.7)),
    (-643.669, 0.05, (1.5425, 29.1)),  # 5
    (1526.834, 2.8, None),
    (-228.046, 3.4, (1.834, 37.2)),
    (129.968, 0.73, None),
    (72.569, 8.93, (1.4875, 70.2)),
    (5162.619, 13.48, None),  # 10
    (43.936, 3.5, (1.8052, 25.4)),
    (37.942, 10.71, None),
    (INF, 4.0, None),  # 13: stop
    (139.29, 4.0, (1.7215, 29.2)),
    (-133.808, 2.0, (1.883, 40.8)),  # 15
    (81.708, 29.31, None),
    (133.715, 1.8, (1.8467, 23.8)),
    (27.935, 8.13, (1.6668, 33.1)),
    (-60.022, 0.15, None),
    (90.843, 6.0, (1.834, 37.2)),  # 20
    (-39.347, 2.3, (1.7725, 49.6)),
    (26.618, 5.82, None),
    (-26.518, 1.5, (1.4875, 70.2)),
    (-107.094, 2.58, None),
    (50.997, 9.0, (1.5481, 45.8)),  # 25
    (-31.115, 3.0, (1.883, 40.8)),
    (-64.669, 74.963967, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-6")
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
