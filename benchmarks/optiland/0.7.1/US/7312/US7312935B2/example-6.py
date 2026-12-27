"""US7312935B2/example-6: camera lens, 7 elements, 51.8 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 51.8 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.735, 3.95, (1.7867, 49.2)),  # 1
    (497.417, 2.0, None),
    (24.542, 3.2, (1.78, 50)),
    (40.792, 1.8, None),
    (107.73, 1.0, (1.5912, 31.7)),  # 5
    (-287.522, 2.03, (1.6625, 30.9)),
    (18.107, 6.45, None),
    (INF, 6.12, None),  # 8: stop
    (-18.549, 2.61, (1.676, 30)),
    (-289.597, 5.0, (1.796, 48.2)),  # 10
    (-23.422, 0.15, None),
    (98.275, 2.94, (1.78, 50)),
    (-83.594, 37.514004, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7312935B2/example-6")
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
