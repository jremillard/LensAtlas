"""US7164544B2/example-2: telephoto lens, 15 elements, 294 mm, f/4.14. Optiland 0.7.1.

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
    (145.785, 7.78, (1.66196, 56.7)),
    (-409.049, 1.26, 1.78927),
    (-225.467, 0.15, None),  # 5
    (79.549, 6.24, (1.63119, 59.2)),
    (189.549, 5.19, None),
    (-231.046, 3.4, (1.85, 23)),
    (205.144, 25.48, None),
    (83.098, 6.53, (1.60363, 40)),  # 10
    (-503.582, 0.15, None),
    (52.453, 4.0, (1.85, 23)),
    (35.937, 10.06, None),
    (INF, 0.91, None),  # 14: stop
    (54.529, 4.69, (1.65301, 31.6)),  # 15
    (288.972, 2.0, (1.885, 41)),
    (42.732, 28.15, None),
    (123.421, 2.4, (1.85, 23)),
    (32.856, 7.01, (1.61831, 34.8)),
    (-57.494, 0.15, None),  # 20
    (181.625, 3.65, (1.77638, 25.2)),
    (-70.687, 2.4, (1.86287, 42.5)),
    (39.43, 5.3, None),
    (-29.062, 2.4, (1.53724, 65.6)),
    (-69.241, 3.31, None),  # 25
    (68.42, 6.07, (1.61596, 35)),
    (-47.67, 2.4, (1.885, 41)),
    (-112.533, 65.391128, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7164544B2/example-2")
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
