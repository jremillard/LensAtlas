"""US3659924A/example-1: microscope objective, 8 elements, 1.828 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.828 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.566, 1.2, (1.6171, 53.9)),  # 1: stop
    (INF, 3.08, (1.80784, 40.74)),
    (-7.3, 12.74, None),
    (21.853, 3.28, (1.48651, 84.46)),
    (-4.996, 1.2, (1.80491, 25.42)),  # 5
    (4.2, 3.32, (1.78833, 50.47)),
    (-13.456, 0.3, None),
    (4.874, 2.788, (1.8805, 41.01)),
    (11.94, 0.02, None),
    (1.571, 1.5, (1.8805, 41.01)),  # 10
    (1.239, 0.5, (1.517, 64.54)),
    (INF, 0.2109, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3659924A/example-1")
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
