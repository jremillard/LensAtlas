"""US4792219A/embodiment-3: camera lens, 9 elements, 100 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.7838, 7.7996, (1.6968, 55.52)),  # 1
    (1041.9554, 0.1167, None),
    (42.7287, 14.0103, (1.713, 53.84)),
    (76.1347, 1.211, None),
    (156.5924, 3.822, (1.74, 28.29)),  # 5
    (27.1363, 11.8882, None),
    (INF, 4.7775, None),  # 7: stop
    (-42.441, 2.1221, (1.56732, 42.83)),
    (-532.6149, 2.0221, None),
    (-112.3871, 4.9997, (1.744, 44.73)),  # 10
    (-63.3587, 0.1667, None),
    (85.563, 4.8331, (1.7725, 49.66)),
    (-153.0026, 0.8888, None),
    (-1087.1052, 2.111, (1.51742, 52.41)),
    (53.3337, 3.6554, None),  # 15
    (105.3986, 3.3331, (1.69895, 30.12)),
    (70.6361, 3.3554, None),
    (70.5272, 8.4995, (1.6516, 58.52)),
    (-118.0057, 44.2864, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4792219A/embodiment-3")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
