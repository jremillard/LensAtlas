"""US10168513B2/example-1: camera lens, 20 elements, 18.954 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 18.954 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.24179, 2.3, (2.001, 29.13)),  # 1
    (36.36367, 12.396, None),
    (-159.96478, 2.199, (1.90043, 37.37)),
    (107.72364, 10.43, None),
    (68.75317, 4.094, (1.72084, 27.06)),  # 5
    (110.51072, 9.897, None),
    (-510.10131, 3.814, (1.59135, 68.82)),
    (-116.83894, 7.167, None),
    (116.55003, 2.2, (1.7769, 26.16)),
    (49.94545, 13.319, (1.52189, 77.37)),  # 10
    (-77.88064, 0.12, None),
    (62.90982, 3.661, (1.87893, 41.16)),
    (136.05012, 1.071, None),
    (55.52215, 4.442, (1.59282, 68.62)),
    (305.49002, 0.499, None),  # 15
    (73.27567, 1.199, (1.9, 35.22)),
    (22.56967, 5.871, None),
    (-41.89884, 1.2, (1.59282, 68.62)),
    (48.6268, 0.12, None),
    (34.85092, 4.364, (1.9, 22.99)),  # 20
    (-72.06425, 5.347, None),
    (-31.23903, 2.0, (1.89982, 36.86)),
    (167.99167, 19.81, None),
    (102.81542, 1.051, (1.9, 35.43)),
    (30.34761, 6.224, (1.48789, 86.36)),  # 25
    (-63.72015, 0.151, None),
    (45.14367, 3.16, (1.89999, 38)),
    (260.36165, 16.671, None),
    (INF, 8.811, None),  # 29: stop
    (65.53926, 2.832, (1.9, 38)),  # 30
    (-523.43116, 7.492, None),
    (81.27867, 1.9, (1.78519, 31.9)),
    (23.99563, 6.685, (1.497, 81.54)),
    (-56.11055, 2.597, None),
    (48.3045, 10.01, (1.497, 81.54)),  # 35
    (-22.30546, 3.0, (1.98943, 29.91)),
    (125.66404, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 24.682, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-1")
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
