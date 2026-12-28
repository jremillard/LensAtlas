"""US4210388A/example-1: wide-angle lens, 11 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (205.67, 18.6, (1.639, 44.9)),  # 1
    (529.3, 0.6, None),
    (101.53, 6.28, (1.734, 51.5)),
    (52.977, 23.26, None),
    (227.95, 5.63, (1.7725, 49.6)),  # 5
    (62.233, 10.7, None),
    (640.47, 15.86, (1.61659, 36.6)),
    (INF, 3.26, None),
    (INF, 23.26, (1.61659, 36.6)),
    (-2015.3, 0.47, None),  # 10
    (110.65, 6.98, (1.6968, 55.5)),
    (68.419, 36.28, (1.5934, 34.8)),
    (-170.19, 2.21, None),
    (INF, 15.46, None),  # 14: stop
    (-1046.5, 17.58, (1.72, 43.7)),  # 15
    (-88.372, 6.98, (1.84666, 23.9)),
    (212.47, 10.0, None),
    (-232.47, 13.95, (1.713, 53.9)),
    (-88.093, 0.47, None),
    (459.95, 13.95, (1.72, 50.2)),  # 20
    (-199.86, 177.3445, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4210388A/example-1")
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
