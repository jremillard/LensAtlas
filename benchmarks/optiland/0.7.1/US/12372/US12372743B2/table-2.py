"""US12372743B2/table-2: camera lens, 13 elements, 16.01 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 16.01 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.695, 5.679, (1.804, 46.53)),  # 1
    (-3182.289, 0.38, None),
    (122.771, 1.4, (1.5163, 64.14)),
    (13.804, 6.287, None),
    (-47.382, 1.2, (1.9229, 18.9)),  # 5
    (19.501, 7.665, None),
    (-88.131, 1.2, (1.5163, 64.14)),
    (29.255, 6.385, (1.7995, 42.22)),
    (-29.201, 2.742, None),
    (25.387, 5.4, (1.8929, 20.36)),  # 10
    (80.878, 9.028, None),
    (INF, 2.625, None),  # 12: stop
    (-43.464, 1.0, (1.738, 32.33)),
    (15.414, 4.872, (1.497, 81.54)),
    (-25.594, 0.4, None),  # 15
    (200.0, 4.287, (1.497, 81.54)),
    (-12.5, 1.0, (1.8929, 20.36)),
    (-26.107, 0.2, None),
    (42.31, 5.048, (1.5952, 67.73)),
    (-12.839, 1.0, (1.5174, 52.2)),  # 20
    (19.708, 1.326, None),
    (27.166, 2.922, (1.9037, 31.34)),
    (-141.413, 17.79, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12372743B2/table-2")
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
