"""US7791824B2/embodiment-2: camera lens, 9 elements, 84.98 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 84.98 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.992, 10.01, (1.618, 63.4)),  # 1
    (-644.661, 0.1, None),
    (44.293, 7.612, (1.7725, 49.6)),
    (107.011, 2.811, None),
    (423.656, 4.402, (1.6727, 32.2)),  # 5
    (31.691, 2.365, None),
    (39.549, 7.879, (1.497, 81.6)),
    (-1892.483, 2.886, None),
    (-169.586, 3.816, (1.84666, 23.8)),
    (-54.935, 1.8, (1.60562, 43.7)),  # 10
    (29.224, 13.654, None),
    (INF, 5.246, None),  # 12: stop
    (-32.92, 2.0, (1.68893, 31.2)),
    (88.868, 6.85, (1.8042, 46.5)),
    (-40.746, 0.1, None),  # 15
    (76.063, 4.128, (1.8042, 46.5)),
    (-172.864, 35.864, None),
    (INF, 3.7, (1.5168, 64.2)),
    (INF, 0.726, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7791824B2/embodiment-2")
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
