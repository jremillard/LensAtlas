"""US9612424B2/example-5: camera lens, 16 elements, 1 mm, f/1.9. Optiland 0.7.1.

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
    (3.087415, 0.3822, (1.7859, 44.2)),  # 1
    (-13.798931, 0.0982, (1.497, 81.54)),
    (0.895368, 0.4849, None),
    (2.305932, 0.0621, (1.618, 63.33)),
    (1.080545, 0.3417, None),  # 5
    (-1.220676, 0.0529, (1.80809, 22.76)),
    (2.121321, 0.2475, (1.43875, 94.93)),
    (-5.492339, 0.0576, None),
    (31.366299, 0.2415, (1.834, 37.16)),
    (-1.623877, 0.0076, None),  # 10
    (2.332739, 0.1894, (1.84139, 24.56)),
    (-14.947386, 0.4702, None),
    (1.477198, 0.2396, (1.618, 63.33)),
    (-1.358832, 0.0481, (1.51742, 52.43)),
    (0.938717, 0.2278, None),  # 15
    (INF, 0.2585, None),  # 16: stop
    (-8.497068, 0.0561, (1.83481, 42.73)),
    (1.110325, 0.2213, (1.618, 63.33)),
    (-1.660461, 0.077, None),
    (-0.757333, 0.0481, (1.58267, 46.42)),  # 20
    (-1.429189, 0.0262, None),
    (-20.557595, 0.3195, (1.497, 81.54)),
    (-0.76856, 0.0513, (1.84666, 23.78)),
    (-1.294897, 0.008, None),
    (-3.439448, 0.2103, (1.64, 60.08)),  # 25
    (-1.282361, 0.008, None),
    (6.069758, 0.1656, (1.834, 37.16)),
    (-6.069758, 0.2004, None),
    (INF, 0.0922, (1.51633, 64.14)),
    (INF, 1.1234, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612424B2/example-5")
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
