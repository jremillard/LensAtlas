"""US7312935B2/example-8: camera lens, 6 elements, 100 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.721, 7.59, (1.885, 41)),  # 1
    (162.194, 0.15, None),
    (37.531, 6.8, (1.811, 46.7)),
    (74.835, 3.0, (1.6356, 22.7)),
    (212.059, 8.01, (1.85, 23)),  # 5
    (23.371, 10.71, None),
    (INF, 15.69, None),  # 7: stop
    (-29.589, 7.53, (1.85, 23)),
    (-40.187, 0.15, None),
    (357.666, 7.71, (1.6947, 54.4)),  # 10
    (-60.971, 46.310712, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-8")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
