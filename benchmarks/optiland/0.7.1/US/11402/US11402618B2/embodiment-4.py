"""US11402618B2/embodiment-4: microscope objective, 11 elements, 45 mm, NA 0.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 21.6

ROWS = [  # radius, thickness, index
    (17.2175, 4.0031, 1.49846),  # 1
    (76.6386, 0.3, None),
    (24.9437, 3.4662, 1.43986),
    (-85.3746, 0.7, 1.51825),
    (28.6539, 0.4, None),  # 5
    (19.3353, 3.4385, 1.43986),
    (-48.9812, 1.0902, 1.48915),
    (114.7877, 0.5, None),
    (9.8529, 3.4328, 1.43986),
    (-133.0254, 2.8398, 1.75844),  # 10
    (6.2208, 4.0752, None),
    (-7.3946, 0.5, 1.51825),
    (7.6703, 5.4593, 1.43986),
    (-11.5699, 4.1897, None),
    (17.9676, 2.6598, 1.51825),  # 15
    (-24.9359, 1.0, 1.88815),
    (-21.7946, 10.964, None),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11402618B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
