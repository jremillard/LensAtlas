"""US6115188A/example-7: telephoto lens, 15 elements, 392.63 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.63 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (230.594, 19.5, (1.496999, 81.6)),  # 1
    (-485.236, 25.0, None),
    (116.456, 18.5, (1.496999, 81.6)),
    (16559.44, 3.16, None),
    (-598.951, 5.0, (1.834807, 42.7)),  # 5
    (180.809, 5.0, None),
    (101.603, 18.0, (1.43387, 95.1)),
    (-1247.77, 0.3, None),
    (61.716, 8.0, (1.51633, 64.2)),
    (49.261, 32.01, None),  # 10
    (554.747, 5.5, (1.805181, 25.4)),
    (-143.642, 3.2, (1.882997, 40.8)),
    (113.429, 80.43, None),
    (INF, 3.0, None),  # 14: stop
    (147.302, 2.0, (1.846658, 23.9)),  # 15
    (48.444, 7.5, (1.772499, 49.6)),
    (-261.799, 2.5, None),
    (94.352, 4.8, (1.846659, 23.8)),
    (-180.338, 2.0, (1.696797, 55.5)),
    (37.593, 7.0, None),  # 20
    (-125.641, 2.0, (1.772499, 49.6)),
    (90.522, 3.0, None),
    (71.238, 7.0, (1.48749, 70.2)),
    (-100, 0.3, None),
    (56.853, 5.5, (1.804, 46.6)),  # 25
    (2177.114, 0.98, None),
    (-288.865, 2.5, (1.882997, 40.8)),
    (127.69, 10.0, None),
    (INF, 10.0, None),
    (INF, 2.0, (1.51633, 64.2)),  # 30
    (INF, 52.9099, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6115188A/example-7")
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
