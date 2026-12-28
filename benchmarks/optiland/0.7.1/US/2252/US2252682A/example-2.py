"""US2252682A/example-2: camera lens, 7 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.7, 12.9, (1.617, 55)),  # 1
    (505, 0.1, None),
    (37.5, 15.7, (1.541, 59.9)),
    (INF, 3.9, (1.649, 33.8)),
    (26.3, 10.0, None),  # 5
    (INF, 6.0, None),  # 6: stop
    (-43.5, 3.5, (1.516, 64)),
    (196, 3.9, (1.72, 29.3)),
    (44.8, 13.3, (1.744, 45.8)),
    (-65.4, 6.3, None),  # 10
    (89, 5.3, (1.617, 55)),
    (INF, 49.2691, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2252682A/example-2")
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
