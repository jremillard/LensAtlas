"""US2084714A/example-1: camera lens, 4 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3242, 0.0599, (1.6202, 60)),  # 1
    (-5.798, 0.0655, None),
    (-0.585, 0.0288, (1.5785, 42.3)),
    (0.2761, 0.0655, None),  # 4: stop
    (-5.798, 0.0215, (1.5315, 49.1)),  # 5
    (0.2618, 0.0879, (1.6202, 60)),
    (-0.4236, 0.8197, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2084714A/example-1")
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
