"""US7791824B2/embodiment-4: camera lens, 9 elements, 84.02 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent
EPD = 84.02 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.461, 9.106, (1.618, 63.4)),  # 1
    (-353.881, 0.1, None),
    (40.112, 9.848, (1.8042, 46.5)),
    (147.822, 0.778, None),
    (224.791, 2.5, (1.71736, 29.5)),  # 5
    (29.131, 2.047, None),
    (35.404, 6.484, (1.497, 81.6)),
    (81.451, 6.041, None),
    (-148.61, 3.683, (1.84666, 23.8)),
    (-52.435, 1.8, (1.6485, 53)),  # 10
    (32.325, 14.849, None),
    (INF, 4.307, None),  # 12: stop
    (-47.483, 2.382, (1.72825, 28.3)),
    (61.565, 7.266, (1.816, 46.6)),
    (-44.23, 0.1, None),  # 15
    (56.697, 4.088, (1.8042, 46.5)),
    (1000.0, 37.01, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7791824B2/embodiment-4")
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
