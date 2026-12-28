"""US4447137A/example-2: telephoto lens, 7 elements, 135 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 135 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.398, 12.9, (1.62041, 60.3)),  # 1
    (4020.868, 0.1, None),
    (52.33, 4.82, (1.72342, 37.9)),
    (31.309, 15.0, (1.6968, 55.5)),
    (94.161, 4.05, None),  # 5
    (461.054, 8.17, (1.6727, 32.1)),
    (30.267, 17.19, None),
    (INF, 17.19, None),  # 8: stop
    (-41.362, 4.37, (1.70154, 41.2)),
    (-40.027, 6.87, None),  # 10
    (71.985, 4.05, (1.72, 46)),
    (143.722, 4.0, None),
    (248.646, 4.0, (1.7, 48.1)),
    (1506.638, 40.7543, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4447137A/example-2")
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
