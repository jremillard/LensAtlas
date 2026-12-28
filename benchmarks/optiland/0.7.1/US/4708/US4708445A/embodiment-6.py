"""US4708445A/embodiment-6: camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.206, 0.0278, (1.60342, 38.01)),  # 1
    (0.5894, 0.0402, None),
    (1.8201, 0.0676, (1.72916, 54.68)),
    (-1.7383, 0.0024, None),
    (0.4099, 0.1216, (1.7725, 49.66)),  # 5
    (0.754, 0.0304, None),
    (4.9772, 0.0233, (1.58144, 40.75)),
    (0.3856, 0.1036, None),
    (INF, 0.0996, None),  # 9: stop
    (-0.473, 0.0216, (1.6825, 44.65)),  # 10
    (4.6709, 0.0929, (1.72, 46.03)),
    (-0.7102, 0.002, None),
    (-1.6505, 0.0573, (1.7725, 49.66)),
    (-0.5942, 0.002, None),
    (3.5444, 0.0845, (1.7725, 49.66)),  # 15
    (-0.6641, 0.0255, (1.7552, 27.51)),
    (-4.3126, 0.7671, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4708445A/embodiment-6")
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
