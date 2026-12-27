"""US7164544B2/example-5: telephoto lens, 15 elements, 294 mm, f/4.14. Optiland 0.7.1.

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
    (112.548, 9.52, (1.55843, 64)),
    (-335.76, 0.15, None),
    (61.421, 5.87, (1.62227, 60.1)),  # 5
    (95.489, 4.57, 1.6959),
    (499.7, 0.92, None),
    (1587.38, 3.4, (1.85, 23)),
    (45.822, 4.14, None),
    (44.645, 8.35, (1.7118, 51)),  # 10
    (118.575, 4.51, None),
    (34.739, 4.81, (1.62, 60.3)),
    (28.293, 21.32, None),
    (INF, 2.63, None),  # 14: stop
    (93.808, 4.14, (1.7186, 27.5)),  # 15
    (-126.099, 2.0, (1.885, 41)),
    (51.473, 20.82, None),
    (87.907, 2.4, (1.85, 23)),
    (31.11, 7.22, (1.59105, 38.1)),
    (-47.939, 0.15, None),  # 20
    (175.369, 4.58, (1.84876, 23)),
    (-38.666, 2.4, (1.885, 41)),
    (31.994, 5.72, None),
    (-24.511, 2.4, (1.78, 50)),
    (-39.09, 3.79, None),  # 25
    (60.515, 7.83, (1.61268, 35.4)),
    (-29.65, 2.4, (1.85, 23)),
    (-66.516, 65.623624, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7164544B2/example-5")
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
