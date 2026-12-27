"""US10168513B2/example-2: camera lens, 20 elements, 18.852 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 18.852 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.2347, 2.3, (2.001, 29.13)),  # 1
    (35.78947, 12.731, None),
    (-159.0383, 2.199, (1.90043, 37.37)),
    (106.64171, 9.965, None),
    (68.89785, 4.026, (1.72018, 27.1)),  # 5
    (108.88536, 10.803, None),
    (-521.31279, 3.703, (1.58864, 69.19)),
    (-120.73054, 7.236, None),
    (116.44845, 2.2, (1.80127, 27.16)),
    (52.39928, 13.319, (1.52233, 77.29)),  # 10
    (-73.28829, 0.12, None),
    (63.70101, 3.537, (1.88243, 40.82)),
    (132.10539, 1.153, None),
    (54.00777, 4.196, (1.57131, 71.52)),
    (287.09824, 0.623, None),  # 15
    (73.8346, 1.199, (1.9, 33.01)),
    (22.63769, 5.89, None),
    (-43.20111, 1.2, (1.59282, 68.62)),
    (51.32314, 0.12, None),
    (37.26063, 4.317, (1.9, 23.07)),  # 20
    (-63.84021, 3.384, None),
    (-33.92273, 2.0, (1.89879, 37.68)),
    (264.90729, 25.164, None),
    (103.60879, 1.05, (1.9, 35.82)),
    (30.20395, 6.093, (1.47565, 88.42)),  # 25
    (-85.42533, 0.15, None),
    (44.88548, 3.177, (1.9, 38)),
    (212.80129, 17.483, None),
    (INF, 9.291, None),  # 29: stop
    (64.18568, 3.074, (1.89999, 38)),  # 30
    (-338.70465, 9.583, None),
    (82.91454, 1.215, (1.74935, 29.32)),
    (23.17418, 6.762, (1.497, 81.54)),
    (-61.71318, 1.566, None),
    (50.42563, 10.01, (1.497, 81.54)),  # 35
    (-22.03001, 3.0, (1.98635, 30.12)),
    (103.79307, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 24.283, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168513B2/example-2")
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
