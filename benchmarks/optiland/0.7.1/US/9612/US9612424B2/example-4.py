"""US9612424B2/example-4: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.251613, 0.3417, (1.883, 40.76)),  # 1
    (-13.16385, 0.0984, (1.497, 81.54)),
    (0.833197, 0.4858, None),
    (2.287082, 0.0622, (1.883, 40.76)),
    (1.108452, 0.3389, None),  # 5
    (-0.958608, 0.053, (1.80809, 22.76)),
    (1.392784, 0.3359, (1.71299, 53.87)),
    (-1.982001, 0.0572, None),
    (-3.354714, 0.1648, (1.85026, 32.27)),
    (-1.534351, 0.0076, None),  # 10
    (2.058689, 0.2368, (1.84666, 23.88)),
    (-4.787336, 0.5037, None),
    (-1.954583, 0.0486, (1.804, 46.58)),
    (13.888474, 0.1726, (1.58913, 61.14)),
    (-1.480484, 0.2234, None),  # 15
    (INF, 0.3101, None),  # 16: stop
    (3.579404, 0.0562, (1.883, 40.76)),
    (0.968996, 0.2218, (1.497, 81.54)),
    (-2.681773, 0.0815, None),
    (-0.867107, 0.0482, (1.59551, 39.24)),  # 20
    (-2.905403, 0.028, None),
    (-3.34795, 0.2924, (1.497, 81.54)),
    (-0.701811, 0.0514, (1.84666, 23.88)),
    (-1.158778, 0.008, None),
    (-7.066487, 0.2092, (1.788, 47.37)),  # 25
    (-1.54052, 0.008, None),
    (6.018227, 0.1662, (1.83481, 42.71)),
    (-6.018227, 0.2007, None),
    (INF, 0.0923, (1.51633, 64.14)),
    (INF, 1.1239, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612424B2/example-4")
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
