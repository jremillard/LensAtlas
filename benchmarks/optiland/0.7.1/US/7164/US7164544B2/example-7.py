"""US7164544B2/example-7: telephoto lens, 15 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 294 / 4.14

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (INF, 3.3, (1.586, 58.6)),  # 1
    (INF, 0.15, None),
    (141.718, 8.48, (1.6921, 54.6)),
    (-300.981, 0.15, None),
    (69.712, 7.54, (1.57006, 63.2)),  # 5
    (201.29, 0.39, 2.30377),
    (237.036, 2.83, None),
    (-2755.213, 3.4, (1.86309, 27.7)),
    (104.369, 14.07, None),
    (49.329, 7.09, (1.5509, 45.1)),  # 10
    (144.149, 0.15, None),
    (49.353, 4.0, (1.85, 23)),
    (33.679, 11.16, None),
    (INF, 1.61, None),  # 14: stop
    (74.687, 8.61, (1.65355, 31.6)),  # 15
    (-606.849, 2.0, (1.885, 41)),
    (53.605, 28.29, None),
    (139.465, 2.4, (1.85, 23)),
    (32.762, 6.41, (1.57141, 41.1)),
    (-51.644, 0.15, None),  # 20
    (740.343, 4.31, (1.84492, 26.4)),
    (-34.934, 2.4, (1.78, 50)),
    (38.787, 4.84, None),
    (-27.519, 2.4, (1.62, 60.3)),
    (-44.237, 9.68, None),  # 25
    (63.437, 6.3, (1.56293, 42.6)),
    (-43.809, 2.4, (1.885, 41)),
    (-100.524, 65.453895, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7164544B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    if isinstance(glass, tuple):
        glass = AbbeMaterial(*glass, model="buchdahl")
    elif glass:
        glass = IdealMaterial(glass)
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=glass or "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
