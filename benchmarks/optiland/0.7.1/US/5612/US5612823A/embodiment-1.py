"""US5612823A/embodiment-1: eyepiece, 6 elements, 10 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.242, 4.625, (1.6727, 32.1)),  # 1: stop
    (-6.253, 1.3, (1.6228, 57)),
    (779.044, 21.105, None),
    (-40.196, 4.185, (1.58913, 61.2)),
    (-20.892, 0.3, None),  # 5
    (38.529, 1.7, (1.78472, 25.7)),
    (13.807, 12.007, (1.58913, 61.2)),
    (-59.157, 0.3, None),
    (21.001, 6.628, (1.58913, 61.2)),
    (-70.847, 17.1681, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5612823A/embodiment-1")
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
