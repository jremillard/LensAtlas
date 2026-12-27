"""US9423596B2/example-4: camera lens, 20 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.0436, 0.39, (1.7725, 49.6)),  # 1
    (6.6882, 0.01, None),
    (1.5472, 0.11, (1.56883, 56.36)),
    (0.9213, 0.52, None),
    (4.013, 0.07, (1.84661, 23.78)),  # 5
    (0.968, 0.34, None),
    (-9.287, 0.07, (1.52249, 59.84)),
    (2.0845, 0.58, None),
    (7.478, 0.5, (1.834, 37.16)),
    (-0.9126, 0.0, (1.56002, 37.65)),  # 10
    (-0.9126, 0.05, (1.7847, 26.29)),
    (-4.1731, 0.18, None),
    (12.0559, 0.13, (1.84661, 23.78)),
    (-7.0047, 0.29, None),
    (-2.301, 0.05, (1.816, 46.62)),  # 15
    (13.355, 0.0, (1.56002, 37.65)),
    (13.355, 0.2, (1.84661, 23.78)),
    (-2.0863, 0.01, None),
    (1.1627, 0.13, (1.48749, 70.23)),
    (1.6576, 0.23, None),  # 20
    (INF, 0.16, None),  # 21: stop
    (2.3427, 0.07, (1.56732, 42.82)),
    (1.3539, 0.34, None),
    (3.639, 0.09, (1.74, 28.3)),
    (1.1022, 0.0, (1.56002, 37.65)),  # 25
    (1.1022, 0.25, (1.497, 81.54)),
    (-4.3854, 0.02, None),
    (22.5077, 0.26, (1.497, 81.54)),
    (-0.8813, 0.0, (1.56002, 37.65)),
    (-0.8813, 0.07, (1.7847, 26.29)),  # 30
    (-3.1054, 0.21, None),
    (4.2973, 0.26, (1.6779, 55.34)),
    (-2.2915, 0.14, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 1.33, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423596B2/example-4")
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
