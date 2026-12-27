"""US7312935B2/example-3: camera lens, 8 elements, 51.8 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.8 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.153, 4.59, (1.7808, 49.9)),  # 1
    (-664.747, 1.5, None),
    (32.303, 3.98, (1.885, 41)),
    (55.984, 2.11, None),
    (303.165, 5.0, (1.654, 31.5)),  # 5
    (21.855, 7.08, None),
    (INF, 0.3, None),  # 7: stop
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 0.23, (1.5912, 31.7)),
    (-471.686, 6.09, None),  # 10
    (-20.113, 1.97, (1.8594, 26.2)),
    (-506.924, 5.83, (1.78, 50)),
    (-31.008, 0.15, None),
    (-147.555, 4.14, (1.885, 41)),
    (-34.876, 0.15, None),  # 15
    (99.367, 2.93, (1.78, 50)),
    (-397.5776, 37.505801, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-3")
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
