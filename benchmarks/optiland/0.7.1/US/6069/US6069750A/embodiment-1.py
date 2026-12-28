"""US6069750A/embodiment-1: eyepiece, 5 elements, 20 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-46.757, 2.422, (1.78471, 25.7)),  # 1: stop
    (40.2, 2.222, None),
    (86.374, 9.962, (1.6968, 55.5)),
    (-24.423, 0.269, None),
    (31.459, 11.742, (1.6204, 60.3)),  # 5
    (-30.044, 2.422, (1.78471, 25.7)),
    (-179.985, 0.269, None),
    (44.525, 5.262, (1.6968, 55.5)),
    (-214.599, 16.6289, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6069750A/embodiment-1")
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
