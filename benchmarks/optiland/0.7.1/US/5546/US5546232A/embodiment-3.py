"""US5546232A/embodiment-3: camera lens, 7 elements, 35.96 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 35.96 / 3.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.54, 1.65, (1.7725, 49.6)),  # 1
    (16.866, 6.51, None),
    (-103.932, 1.6, (1.8061, 40.9)),
    (-518.96, 0.1, None),
    (22.598, 2.77, (1.80518, 25.4)),  # 5
    (31.345, 27.99, None),
    (INF, 1.2, None),  # 7: stop
    (47.904, 3.21, (1.6968, 55.5)),
    (-47.904, 0.1, None),
    (15.447, 4.81, (1.51633, 64.1)),  # 10
    (-43.109, 5.61, (1.834, 37.2)),
    (15.15, 3.68, None),
    (-67.864, 2.44, (1.58267, 46.4)),
    (-25.449, 42.5938, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5546232A/embodiment-3")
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
