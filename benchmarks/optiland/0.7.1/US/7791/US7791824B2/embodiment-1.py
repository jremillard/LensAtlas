"""US7791824B2/embodiment-1: camera lens, 9 elements, 84.95 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84.95 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (194.328, 5.142, (1.618, 63.4)),  # 1
    (-503.431, 0.1, None),
    (57.278, 8.976, (1.497, 81.6)),
    (590.419, 0.1, None),
    (39.122, 8.408, (1.72916, 54.7)),  # 5
    (108.077, 1.52, None),
    (166.262, 2.5, (1.68893, 31.2)),
    (30.27, 10.96, None),
    (-118.006, 3.05, (1.84666, 23.8)),
    (-61.142, 1.8, (1.54072, 47.2)),  # 10
    (39.859, 19.349, None),
    (INF, 3.18, None),  # 12: stop
    (-98.407, 2.0, (1.69895, 30.1)),
    (50.395, 6.683, (1.8042, 46.5)),
    (-67.563, 0.2, None),  # 15
    (57.545, 3.726, (1.8042, 46.5)),
    (379.253, 35.864, None),
    (INF, 3.7, (1.5168, 64.2)),
    (INF, 0.733, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7791824B2/embodiment-1")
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
