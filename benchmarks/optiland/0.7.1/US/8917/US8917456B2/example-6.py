"""US8917456B2/example-6: camera lens, 9 elements, 58.19 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 58.19 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.4373, 3.5, (1.755, 52.3)),  # 1
    (617.7504, 0.1, None),
    (29.0, 4.0, (1.72916, 54.7)),
    (54.0884, 0.1, None),
    (17.6348, 3.55, (1.804, 46.6)),  # 5
    (35.0, 1.96, (1.8, 29.8)),
    (13.2126, 4.2, None),
    (INF, 2.6, None),  # 8: stop
    (-1779.0479, 1.0, (1.80518, 25.4)),
    (18.0, 3.01, (1.497, 81.5)),  # 10
    (28.124, 2.62, None),
    (30.9963, 2.17, (1.80518, 25.4)),
    (-140.2612, 1.0, None),
    (-99.1042, 1.0, (1.804, 46.6)),
    (26.7466, 3.0, None),  # 15
    (36.8747, 4.8, (1.713, 53.9)),
    (-45.446, 22.1, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917456B2/example-6")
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
