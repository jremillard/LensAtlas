"""US8873159B2/embodiment-2: camera lens, 10 elements, 51.84 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 51.84 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (180.683, 5.69, (1.8042, 46.5)),  # 1
    (-119.113, 0.1, None),
    (42.434, 4.35, (1.7725, 49.6)),
    (93.419, 3.96, None),
    (-80.423, 1.7, (1.7552, 27.5)),  # 5
    (24.95, 0.15, None),
    (25.468, 7.93, (1.883, 40.8)),
    (-113.724, 2.0, None),
    (511.804, 4.39, (1.84666, 23.8)),
    (-29.78, 1.2, (1.83481, 42.7)),  # 10
    (29.78, 10.536, None),
    (INF, 3.32, None),  # 12: stop
    (-28.408, 4.0, (1.76182, 26.6)),
    (25.172, 6.75, (1.883, 40.8)),
    (-34.54, 2.96, None),  # 15
    (43.014, 5.81, (1.883, 40.8)),
    (-73.337, 1.27, None),
    (-37.293, 1.4, (1.60342, 38)),
    (INF, 19.18, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 0.5, None),
    (INF, -0.004632, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873159B2/embodiment-2")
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
