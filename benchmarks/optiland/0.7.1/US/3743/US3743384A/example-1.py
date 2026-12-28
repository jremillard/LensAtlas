"""US3743384A/example-1: camera lens, 20 elements, 360 mm, f/11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 360 / 11

ROWS = [  # radius, thickness, (index, Abbe number)
    (441.5, 8.0, (1.48606, 81.5)),  # 1
    (-580, 0.2, None),
    (274.2, 9.5, (1.48606, 81.5)),
    (-638.1, 1.0, None),
    (-638.1, 4.0, (1.744, 44.9)),  # 5
    (298.2, 6.0, (1.58913, 61.2)),
    (1281.5, 11.258, None),
    (8939.7, 4.7, (1.7552, 27.5)),
    (-126.6, 2.6, (1.58913, 61.2)),
    (172.9, 6.0, None),  # 10
    (-166.7, 1.3, (1.48606, 81.5)),
    (118.3, 3.0, (1.58875, 51.2)),
    (238.7, 6.0, None),
    (-149.8, 2.6, (1.5168, 64.2)),
    (444.7, 64.853, None),  # 15
    (-3106.9, 3.5, (1.62041, 60.3)),
    (-134.2, 2.6, (1.61293, 36.9)),
    (-203.7, 0.2, None),
    (398.1, 4.7, (1.48606, 81.5)),
    (-143.2, 2.6, (1.7552, 27.5)),  # 20
    (-246.4, 141.1, None),
    (INF, 2.038, None),  # 22: stop
    (344.6, 4.0, (1.51454, 54.6)),
    (-577.7, 6.2, None),
    (85.8, 6.0, (1.48606, 81.5)),  # 25
    (-1535, 13.5, (1.744, 44.9)),
    (80, 6.3, (1.6393, 45)),
    (136.359, 139.4, None),
    (385.1, 2.7, (1.50137, 56.5)),
    (-385.1, 15.2, None),  # 30
    (-124.9, 2.8, (1.74443, 49.4)),
    (87.5, 4.4, (1.60342, 38)),
    (-200.4, 235.2012, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3743384A/example-1")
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
