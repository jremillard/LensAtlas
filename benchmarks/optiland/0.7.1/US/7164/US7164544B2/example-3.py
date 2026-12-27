"""US7164544B2/example-3: telephoto lens, 15 elements, 294 mm, f/4.14. Optiland 0.7.1.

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
    (131.852, 8.56, (1.71943, 53)),
    (-346.555, 0.15, None),
    (72.296, 6.28, (1.60168, 61.3)),  # 5
    (148.006, 1.39, 1.70877),
    (244.534, 2.79, None),
    (-3838.833, 3.4, (1.86248, 27.4)),
    (106.486, 14.62, None),
    (50.572, 6.71, (1.54721, 51.1)),  # 10
    (143.866, 0.15, None),
    (51.21, 4.0, (1.85, 23)),
    (34.493, 10.79, None),
    (INF, 1.67, None),  # 14: stop
    (74.863, 9.03, (1.64171, 32.5)),  # 15
    (-738.691, 2.0, (1.885, 41)),
    (54.049, 29.05, None),
    (179.692, 2.4, (1.85, 23)),
    (32.167, 6.33, (1.56211, 42.8)),
    (-46.491, 0.15, None),  # 20
    (390.958, 4.6, (1.85, 23)),
    (-30.396, 2.4, (1.81818, 46)),
    (37.035, 4.93, None),
    (-24.978, 2.4, (1.78, 50)),
    (-38.861, 7.69, None),  # 25
    (73.09, 7.16, (1.64039, 32.7)),
    (-32.869, 2.4, (1.85, 23)),
    (-73.397, 65.458899, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7164544B2/example-3")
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
