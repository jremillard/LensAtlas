"""US9612424B2/example-6: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.811503, 0.1926, (1.7859, 44.2)),  # 1
    (-44.122145, 0.008, None),
    (2.521631, 0.0982, (1.497, 81.54)),
    (0.887334, 0.4852, None),
    (2.482931, 0.0622, (1.6968, 55.53)),  # 5
    (1.116216, 0.359, None),
    (-1.017341, 0.0529, (1.80809, 22.76)),
    (3.498217, 0.1706, (1.43875, 94.93)),
    (-5.641608, 0.0885, None),
    (-8.819018, 0.2327, (1.834, 37.16)),  # 10
    (-1.418622, 0.0076, None),
    (3.395143, 0.2018, (1.84139, 24.56)),
    (-4.731431, 0.6353, None),
    (1.37101, 0.2881, (1.6968, 55.53)),
    (-1.943081, 0.0481, (1.53172, 48.84)),  # 15
    (0.997555, 0.2113, None),
    (INF, 0.268, None),  # 17: stop
    (6.45911, 0.0561, (1.83481, 42.73)),
    (0.952846, 0.2645, (1.497, 81.54)),
    (-1.261655, 0.0622, None),  # 20
    (-0.760596, 0.0481, (1.56732, 42.82)),
    (-9.799699, 0.008, None),
    (4.651409, 0.3972, (1.43875, 94.93)),
    (-0.691673, 0.0513, (1.84666, 23.78)),
    (-0.867648, 0.008, None),  # 25
    (7.996745, 0.1742, (1.71299, 53.87)),
    (-3.649802, 0.008, None),
    (11.552676, 0.1218, (1.834, 37.16)),
    (-11.552676, 0.2005, None),
    (INF, 0.0922, (1.51633, 64.14)),  # 30
    (INF, 1.12, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612424B2/example-6")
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
