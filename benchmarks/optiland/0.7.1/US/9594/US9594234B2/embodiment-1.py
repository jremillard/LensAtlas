"""US9594234B2/embodiment-1: telephoto lens, 24 elements, 68.763 mm, f/4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 68.763 / 4.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (486.4782, 1.45, (1.834, 37.34)),  # 1
    (83.3399, 0.01, (1.56732, 42.84)),
    (83.3399, 5.51, (1.497, 81.61)),
    (-172.8214, 0.15, None),
    (63.2093, 5.2914, (1.48749, 70.44)),  # 5
    (-895.6302, 18.4552, None),
    (INF, 1.8876, None),
    (-96.2544, 0.75, (1.76524, 50.37)),
    (18.4045, 0.01, (1.56732, 42.84)),
    (18.4045, 3.0631, (1.80518, 25.46)),  # 10
    (70.9807, 2.5194, None),
    (-41.5515, 0.7, (1.8042, 46.5)),
    (-10114.4818, 24.514, None),
    (39.247, 4.1119, (1.497, 81.61)),
    (-41.3613, 0.1, None),  # 15
    (40.138, 2.6375, (1.48749, 70.44)),
    (-1692.63, 0.1, None),
    (43.0535, 3.8276, (1.48749, 70.44)),
    (-29.6342, 0.01, (1.56732, 42.84)),
    (-29.6342, 0.7, (1.90739, 33.25)),  # 20
    (119.5406, 6.7, None),
    (-1390.5046, 0.6, (1.77791, 44.07)),
    (18.4637, 0.01, (1.56732, 42.84)),
    (18.4637, 2.3536, (1.90366, 31.31)),
    (48.8224, 2.3, None),  # 25
    (INF, 4.3452, None),  # 26: stop
    (52.7369, 2.8298, (1.56732, 42.84)),
    (-27.8361, 0.1, None),
    (26.5392, 3.2246, (1.54356, 46.62)),
    (-23.1396, 0.01, (1.56732, 42.84)),  # 30
    (-23.1396, 0.6, (1.90366, 31.31)),
    (104.0723, 5.4806, None),
    (54.2263, 1.4342, (1.80518, 25.46)),
    (-61.6536, 0.01, (1.56732, 42.84)),
    (-61.6536, 0.56, (1.74161, 49.8)),  # 35
    (16.9498, 11.0774, None),
    (-24.461, 0.93, (1.48749, 70.44)),
    (-87.3035, 0.0, None),
    (INF, 19.7269, None),
    (INF, 2.8, (1.5168, 64.2)),  # 40
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9594234B2/embodiment-1")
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
