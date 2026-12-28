"""US4793698A/example-1: telephoto lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.757, 4.323, (1.48749, 70.1)),  # 1
    (641.659, 0.13, None),
    (32.35, 4.475, (1.58913, 61)),
    (74.003, 0.13, None),
    (22.613, 4.651, (1.713, 53.8)),  # 5
    (40.543, 2.077, None),
    (41.889, 1.527, (1.76182, 27.5)),
    (15.566, 5.247, None),
    (INF, 2.0, None),  # 9: stop
    (66.442, 1.527, (1.7725, 49.6)),  # 10
    (20.897, 2.329, (1.74077, 27.8)),
    (30.363, 10.753, None),
    (-68.557, 1.527, (1.51633, 64.1)),
    (-183.222, 14.075, None),
    (45.135, 4.055, (1.53172, 48.9)),  # 15
    (-240.88, 34.3594, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4793698A/example-1")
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
