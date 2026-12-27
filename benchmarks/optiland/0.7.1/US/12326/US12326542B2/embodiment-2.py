"""US12326542B2/embodiment-2: camera lens, 10 elements, 84 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 84 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.369, 8.128, (1.94595, 17.98)),  # 1
    (267.229, 3.444, None),
    (42.082, 10.265, (1.59282, 68.62)),
    (-1009.05, 1.9, (1.94595, 17.98)),
    (31.157, 2.949, None),  # 5
    (35.525, 7.158, (1.83481, 42.72)),
    (202.347, 2.22311, None),
    (2411.287, 1.9, (1.70154, 41.15)),
    (30.502, 10.27521, None),
    (INF, 5.0, None),  # 10: stop
    (113.666, 3.0, (1.62004, 36.3)),
    (16.741, 12.404, (1.60311, 60.69)),
    (-48.669, 3.012, None),
    (-32.362, 3.0, (1.70154, 41.15)),
    (44.585, 7.319, (2.00069, 25.46)),  # 15
    (-43.277, 13.664, None),
    (-34.024, 3.0, (1.94595, 17.98)),
    (-61.45, 13.0, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 0.5, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12326542B2/embodiment-2")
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
