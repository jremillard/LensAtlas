"""US8248715B2/example-10: camera lens, 6 elements, 1.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.1321, 0.8, (1.7725, 49.6)),  # 1
    (4.5922, 2.483, None),
    (11.6323, 0.7, (1.7725, 49.6)),
    (2.3456, 2.214, None),
    (-9.3919, 2.955, (1.9229, 18.9)),  # 5
    (-5.9213, 3.329, None),
    (INF, 0.88, None),  # 7: stop
    (7.4504, 2.9, (1.618, 63.3)),
    (-2.9363, 0.261, None),
    (-2.6236, 0.8, (1.9229, 18.9)),  # 10
    (-5.4232, 0.2, None),
    (5.4416, 2.418, (1.618, 63.3)),
    (-18.5211, 2.0766, None),
    (INF, 0.55, (1.5168, 64.2)),
    (INF, 0.45, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-10")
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
