"""US2418001A/example-1: camera lens, 4 elements, 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4765, 0.1078, (1.738, 53.5)),  # 1
    (INF, 0.0843, None),
    (-0.676, 0.0196, (1.651, 33.5)),
    (1.0685, 0.01178, None),
    (INF, 0.00982, None),  # 5: stop
    (1.602, 0.0127, (1.651, 33.5)),
    (0.5027, 0.098, None),
    (2.001, 0.0735, (1.738, 53.5)),
    (-0.5581, 0.7851, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2418001A/example-1")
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
