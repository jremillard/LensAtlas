"""US11994745B2/embodiment-1: camera lens, 9 elements, 35 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.641, 2.82, (1.8081, 22.76)),  # 1
    (42.407, 0.2, None),
    (17.806, 6.27, (1.497, 81.54)),
    (1633.777, 0.243, None),
    (119.959, 2.0, (1.6134, 44.27)),  # 5
    (11.434, 4.66, None),
    (INF, 4.78, None),  # 7: stop
    (-13.365, 1.5, (1.8548, 24.8)),
    (58.53, 6.0, (1.497, 81.54)),
    (-17.008, 1.329, None),  # 10
    (61.353, 5.2, (1.9053, 35.04)),
    (-36.177, 1.797, None),
    (19.74, 8.35, (1.497, 81.54)),
    (-16.759, 2.0, (1.5174, 52.2)),
    (14.063, 3.396, None),  # 15
    (47.525, 5.88, (1.762, 40.1)),
    (-195.809, 15.164, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994745B2/embodiment-1")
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
