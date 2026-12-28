"""US2171274A/example-1: telephoto lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.057, 4.55, (1.55226, 63.3)),  # 1
    (INF, 8.61, None),
    (INF, 9.0, None),  # 3: stop
    (-25.924, 1.8, (1.56735, 42.8)),
    (9.077, 7.37, (1.5891, 61.3)),  # 5
    (-24.582, 5.21, (1.59667, 39.1)),
    (18.515, 7.98, None),
    (39.119, 2.46, (1.67165, 32.3)),
    (-53.602, 51.1748, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2171274A/example-1")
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
