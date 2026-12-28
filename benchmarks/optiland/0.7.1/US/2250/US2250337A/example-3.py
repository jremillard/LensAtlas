"""US2250337A/example-3: camera lens, 6 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.8369, 0.0862, (1.613, 59.4)),  # 1
    (7.008, 0.0021, None),
    (0.4204, 0.1524, (1.613, 59.4)),
    (1.752, 0.0368, (1.621, 36.1)),
    (0.292, 0.1124, None),  # 5
    (INF, 0.0978, None),  # 6: stop
    (-0.3581, 0.0368, (1.6457, 33.9)),
    (0.7508, 0.1682, (1.644, 48.3)),
    (-0.5053, 0.0021, None),
    (3.003, 0.1209, (1.85, 42)),  # 10
    (-1.067, 0.6501, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2250337A/example-3")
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
