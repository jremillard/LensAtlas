"""US9651760B2/example-4: telephoto lens, 13 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (75.7038, 4.6287, (1.48749, 70.24)),  # 1
    (165.6445, 0.5569, None),
    (102.3409, 6.7598, (1.84666, 23.78)),
    (1139.6874, 0.3939, None),
    (48.1118, 10.2518, (1.497, 81.54)),  # 5
    (-206.4169, 3.8979, (1.95375, 32.32)),
    (115.1095, 2.1361, None),
    (85.6576, 3.1884, (1.80518, 25.42)),
    (35.7581, 6.5044, (1.53775, 74.7)),
    (811.1627, 1.05, None),  # 10
    (-800.9298, 2.784, (1.497, 81.54)),
    (34.7658, 12.71, None),
    (INF, 0.0556, None),  # 13: stop
    (49.8608, 2.2329, (1.7847, 26.29)),
    (22.7573, 6.7512, (1.53775, 74.7)),  # 15
    (-104.9717, 2.1159, None),
    (93.1483, 5.7744, (1.92286, 18.9)),
    (-27.929, 7.3129, (1.76182, 26.52)),
    (450.2841, 0.8896, None),
    (-2701.4944, 6.3205, (1.80518, 25.42)),  # 20
    (20.9025, 6.5929, None),
    (22.7752, 8.3257, (1.62588, 35.7)),
    (44.4258, 12.6732, None),
    (INF, 1.1136, (1.51633, 64.14)),
    (INF, 3.6881, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9651760B2/example-4")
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
