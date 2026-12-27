"""US7643228B2/embodiment-14: camera lens, 12 elements, 24.48 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 24.48 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.826, 3.49, (1.62, 60.3)),  # 1
    (356.14, 0.15, None),
    (52.319, 1.0, (1.8823, 38.8)),
    (19.042, 6.35, None),
    (23.018, 2.93, (1.8549, 24.6)),  # 5
    (39.827, 3.93, None),
    (23.589, 0.9, (1.885, 41)),
    (11.029, 4.03, None),
    (67.716, 3.48, (1.8653, 28.6)),
    (-104.585, 1.9, None),  # 10
    (-89.294, 6.0, (1.5386, 48.1)),
    (100.213, 1.63, None),
    (INF, 0.18, None),  # 13: stop
    (41.507, 5.21, (1.8125, 46.6)),
    (-21.714, 3.25, None),  # 15
    (-23.26, 3.0, (1.8539, 24.2)),
    (26.429, 0.6, (1.6356, 22.7)),
    (76.433, 0.05, (1.5648, 20)),
    (48.627, 1.27, None),
    (-38.277, 1.92, (1.6142, 60.6)),  # 20
    (-18.636, 0.15, None),
    (447.518, 2.58, (1.78, 50)),
    (-29.043, 38.004567, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643228B2/embodiment-14")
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
