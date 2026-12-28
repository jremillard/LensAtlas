"""US2499264A/table-b: camera lens, 5 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.5373, 0.1166, (1.691, 54.8)),  # 1
    (1.547, 0.0, None),
    (0.2505, 0.1049, (1.613, 57.6)),
    (0.5793, 0.0152, (1.7, 30.3)),
    (0.1964, 0.1389, None),  # 5
    (INF, 0.1399, None),  # 6: stop
    (-0.2153, 0.0912, (1.613, 36.9)),
    (-0.3187, 0.0, None),
    (2.99, 0.142, (1.621, 60.3)),
    (-0.5782, 0.4434, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2499264A/table-b")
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
