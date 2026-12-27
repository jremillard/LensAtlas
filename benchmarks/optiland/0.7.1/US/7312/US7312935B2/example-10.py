"""US7312935B2/example-10: camera lens, 7 elements, 50 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 50 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.911, 3.47, (1.8727, 32.3)),  # 1
    (61.5, 0.3, None),
    (16.091, 4.32, (1.487, 70.4)),
    (111.986, 1.81, (1.6511, 31.8)),
    (10.821, 4.38, None),  # 5
    (INF, 3.92, None),  # 6: stop
    (-86.245, 4.5, (1.885, 41)),
    (-24.5, 1.0, None),
    (-13.585, 1.8, (1.8478, 23.9)),
    (-46.465, 0.8, (1.6356, 22.7)),  # 10
    (-29.218, 4.77, (1.885, 41)),
    (-16.104, 37.511574, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-10")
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
