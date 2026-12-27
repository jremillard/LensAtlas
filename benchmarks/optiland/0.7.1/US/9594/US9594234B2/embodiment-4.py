"""US9594234B2/embodiment-4: telephoto lens, 27 elements, 152.163 mm, f/4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 152.163 / 4.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (426.3567, 3.0, (1.834, 37.34)),  # 1
    (159.9066, 0.02, (1.56732, 42.84)),
    (159.9066, 10.05, (1.497, 81.61)),
    (-684.4955, 0.3, None),
    (140.0775, 9.1, (1.497, 81.61)),  # 5
    (8733.4134, 64.0, None),
    (558.1944, 4.4, (1.80518, 25.46)),
    (-61.1413, 0.01, (1.56732, 42.84)),
    (-61.1413, 1.6, (1.72916, 54.67)),
    (177.9802, 2.6, None),  # 10
    (583.7869, 1.5, (1.8045, 39.64)),
    (50.6562, 0.01, (1.56732, 42.84)),
    (50.6562, 3.4, (1.80518, 25.46)),
    (142.9473, 3.7, None),
    (-73.851, 1.5, (1.90366, 31.31)),  # 15
    (515.2175, 34.0551, None),
    (432.7323, 4.1, (1.497, 81.61)),
    (-112.931, 0.2, None),
    (73.5789, 5.2184, (1.48749, 70.44)),
    (-95.0713, 0.2, None),  # 20
    (87.0854, 5.1506, (1.48749, 70.44)),
    (-66.1655, 0.01, (1.56732, 42.84)),
    (-66.1655, 1.5, (1.90366, 31.31)),
    (-710.1255, 12.55, None),
    (-236.4657, 0.9, (1.744, 44.79)),  # 25
    (27.5546, 0.01, (1.56732, 42.84)),
    (27.5546, 4.1589, (1.8061, 33.27)),
    (99.2354, 4.55, None),
    (INF, 27.798, None),  # 29: stop
    (65.1174, 4.1342, (1.51742, 52.15)),  # 30
    (-65.1174, 0.2, None),
    (50.5972, 5.4, (1.51823, 58.96)),
    (-48.143, 0.01, (1.56732, 42.84)),
    (-48.143, 1.3, (1.90366, 31.31)),
    (1899.0359, 0.0, None),  # 35
    (INF, 13.6386, None),
    (113.8672, 2.28, (1.83481, 42.72)),
    (25.8597, 6.9561, None),
    (-55.4034, 1.3, (1.48749, 70.44)),
    (29.6386, 0.01, (1.56732, 42.84)),  # 40
    (29.6386, 5.9, (1.72047, 34.71)),
    (-175.0744, 51.0, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9594234B2/embodiment-4")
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
