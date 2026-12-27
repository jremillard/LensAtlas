"""US7791824B2/embodiment-3: camera lens, 9 elements, 84.11 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84.11 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.133, 9.17, (1.618, 63.4)),  # 1
    (-717.758, 0.1, None),
    (41.946, 9.89, (1.8042, 46.5)),
    (122.418, 1.27, None),
    (232.638, 2.5, (1.69895, 30.1)),  # 5
    (30.27, 2.06, None),
    (37.178, 7.91, (1.497, 81.6)),
    (231.052, 4.008, None),
    (-372.945, 4.36, (1.84666, 23.8)),
    (-53.2, 1.8, (1.744, 44.9)),  # 10
    (30.337, 13.552, None),
    (INF, 4.51, None),  # 12: stop
    (-42.944, 2.57, (1.69895, 30.1)),
    (51.699, 7.74, (1.8042, 46.5)),
    (-43.14, 0.1, None),  # 15
    (56.745, 4.04, (1.8042, 46.5)),
    (1000.0, 36.97, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 0.528, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7791824B2/embodiment-3")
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
