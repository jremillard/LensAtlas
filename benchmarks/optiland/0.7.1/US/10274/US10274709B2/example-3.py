"""US10274709B2/example-3: camera lens, 14 elements, 116.312 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 116.312 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (77.12073, 4.852, (1.48749, 70.24)),  # 1
    (-423.87755, 0.15, None),
    (46.47039, 6.246, (1.497, 81.54)),
    (-182.16226, 1.3, (1.72047, 34.71)),
    (36.76489, 0.76, None),  # 5
    (46.4585, 3.996, (1.83481, 42.72)),
    (525.46653, 3.049, None),
    (-303.01778, 1.3, (1.83481, 42.72)),
    (35.34355, 5.236, None),
    (-89.44772, 1.31, (1.56732, 42.82)),  # 10
    (35.92053, 5.5, (1.85478, 24.8)),
    (-350.37437, 21.356, None),
    (INF, 2.0, None),  # 13: stop
    (104.33762, 6.227, (1.59522, 67.73)),
    (-36.53939, 1.3, (1.834, 37.16)),  # 15
    (-78.35512, 24.639, None),
    (-98.53784, 2.681, (1.8, 29.84)),
    (-48.81399, 1.061, None),
    (165.53791, 6.179, (1.497, 81.54)),
    (-39.83303, 1.3, (1.74, 28.3)),  # 20
    (-142.11339, 25.029, None),
    (-50.34783, 1.31, (1.79952, 42.22)),
    (42.38871, 6.25, (1.85026, 32.27)),
    (7916.50148, 36.726, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.031, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274709B2/example-3")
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
