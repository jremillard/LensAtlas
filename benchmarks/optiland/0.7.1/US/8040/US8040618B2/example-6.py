"""US8040618B2/example-6: camera lens, 6 elements, 4.74 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 4.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.494, 2.2, (1.90366, 31.3)),  # 1
    (2.841, 3.0, None),
    (27.86, 1.6, (1.84666, 23.8)),
    (-6.718, 0.79, None),
    (INF, 1.0, None),  # 5: stop
    (-4.568, 0.76, (1.92286, 18.9)),
    (21.72, 0.75, None),
    (-129.4, 1.73, (1.755, 52.3)),
    (-4.864, 0.2, None),
    (8.187, 2.3, (1.788, 47.4)),  # 10
    (-9.087, 1.17, None),
    (-5.207, 0.66, (1.92286, 18.9)),
    (-10.0, 4.65, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-6")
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
