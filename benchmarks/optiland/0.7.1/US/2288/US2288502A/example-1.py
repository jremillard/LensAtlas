"""US2288502A/example-1: camera lens, 4 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # the stop is behind it, no result depends on that
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.3341, 0.068, (1.613, 59.4)),  # 1
    (-2.748, 0.0515, None),
    (-0.5887, 0.0134, (1.579, 40.4)),
    (0.7633, 0.0196, None),
    (-16.62, 0.0134, (1.579, 40.4)),  # 5
    (0.3816, 0.0618, None),  # 6: stop
    (1.198, 0.0587, (1.613, 59.4)),
    (-0.4335, 0.8334, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2288502A/example-1")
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
