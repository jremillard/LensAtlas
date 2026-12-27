"""US7643228B2/embodiment-3: telephoto lens, 16 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 294 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 3.3, (1.586, 58.6)),  # 1
    (INF, 0.15, None),
    (118.585, 9.49, (1.7581, 51)),
    (-282.888, 0.39, (1.7088, 21.63)),
    (-245.58, 0.05, (1.5963, 13.86)),  # 5
    (-304.535, 0.15, None),
    (111.528, 6.25, (1.487, 70.4)),
    (790.662, 5.08, None),
    (-257.29, 3.4, (1.8571, 25.3)),
    (198.501, 0.15, None),  # 10
    (51.772, 7.14, (1.4872, 70.3)),
    (122.949, 8.63, None),
    (48.864, 3.0, (1.6224, 60.1)),
    (34.346, 10.96, None),
    (INF, 0.0, None),  # 15: stop
    (INF, 4.0, None),
    (165.105, 3.24, (1.7308, 26.9)),
    (-171.1, 2.0, (1.885, 41)),
    (81.708, 33.04, None),
    (103.672, 1.6, (1.85, 23)),  # 20
    (27.632, 6.69, (1.624, 36)),
    (-55.631, 0.75, None),
    (INF, 0.0, None),
    (73.585, 4.11, (1.861, 26.8)),
    (-50.59, 1.5, (1.78, 50)),  # 25
    (25.3, 5.81, None),
    (-27.223, 1.5, (1.78, 50)),
    (-56.849, 2.74, None),
    (46.248, 7.0, (1.5348, 49.2)),
    (-30.195, 2.38, (1.885, 41)),  # 30
    (-70.012, 65.526118, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-3")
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
