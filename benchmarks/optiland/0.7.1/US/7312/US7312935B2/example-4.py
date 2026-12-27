"""US7312935B2/example-4: camera lens, 8 elements, 51.8 mm, f/1.41. Optiland 0.7.1.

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
    (51.799, 4.98, (1.78, 50)),  # 1
    (1318.972, 0.15, None),
    (30.962, 3.67, (1.885, 41)),
    (51.048, 1.69, None),
    (121.19, 5.0, (1.646, 32.2)),  # 5
    (19.013, 8.55, None),
    (INF, 8.77, None),  # 7: stop
    (-18.27, 2.31, (1.8573, 25.8)),
    (-1074.998, 1.0, (1.5912, 31.7)),
    (-92.496, 4.65, (1.78, 50)),  # 10
    (-28.842, 0.15, None),
    (-152.856, 4.75, (1.8285, 45.1)),
    (-31.109, 0.15, None),
    (92.675, 3.4, (1.78, 50)),
    (-412.0039, 37.498884, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-4")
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
