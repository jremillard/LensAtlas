"""US8094385B2/embodiment-2: camera lens, 10 elements, 51.54 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 51.54 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-92.3, 2.0, (1.69895, 30.05)),  # 1
    (53.615, 7.63, None),
    (70.647, 8.921, (1.83481, 42.72)),
    (-89.098, 10.905, None),
    (44.445, 5.043, (1.90366, 31.32)),  # 5
    (113.586, 0.2, None),
    (29.801, 4.099, (1.90366, 31.32)),
    (37.681, 2.064, None),
    (54.331, 1.9, (1.69895, 30.05)),
    (21.62, 7.444, None),  # 10
    (INF, 6.369, None),  # 11: stop
    (-27.739, 1.8, (1.84666, 23.78)),
    (75.595, 8.706, (1.618, 63.4)),
    (-35.249, 0.2, None),
    (-176.945, 2.0, (1.84666, 23.78)),  # 15
    (66.57, 6.0, (1.90366, 31.32)),
    (-62.619, 0.2, None),
    (154.78, 4.404, (1.90366, 31.32)),
    (-145.378, 32.6, None),
    (INF, 2.0, (1.5168, 64.2)),  # 20
    (INF, 3.065887, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8094385B2/embodiment-2")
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
