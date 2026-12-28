"""US2124301A/example-1: camera lens, 4 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.63, 11.47, (1.67224, 47)),  # 1
    (INF, 11.49, (1.49303, 66)),
    (-39.93, 2.88, (1.72138, 29.3)),
    (25.07, 3.77, None),
    (INF, 4.0, None),  # 5: stop
    (76.74, 9.86, (1.75806, 27.4)),
    (-112.77, 62.265, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2124301A/example-1")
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
