"""US2720140A/example-3: camera lens, 5 elements, 1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.494833, 0.07259, (1.66672, 48.4)),  # 1
    (1.54246, 0.00165, None),
    (0.227492, 0.10558, (1.62041, 60.3)),
    (-2.86392, 0.01485, (1.72342, 38)),
    (0.161049, 0.111, None),  # 5
    (INF, 0.09356, None),  # 6: stop
    (3.50314, 0.07259, (1.70154, 41.1)),
    (-0.171825, 0.06929, (1.6014, 38.3)),
    (-2.48007, 0.5358, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2720140A/example-3")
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
