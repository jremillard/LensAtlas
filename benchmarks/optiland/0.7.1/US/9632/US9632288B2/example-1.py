"""US9632288B2/example-1: camera lens, 6 elements, 4.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.3645, 1.50001, (1.7725, 49.6)),  # 1
    (2.8412, 1.7, None),
    (19.8425, 2.73472, (1.883, 40.8)),
    (-8.5729, 0.25002, None),
    (INF, 1.2978, None),  # 5: stop
    (24.9302, 0.8, (1.9229, 18.9)),
    (7.1108, 0.5, None),
    (INF, 2.6, (1.7725, 49.6)),
    (-5.7288, 0.10724, None),
    (7.6421, 3.0, (1.618, 63.3)),  # 10
    (-7.6422, 1.00004, None),
    (-7.0265, 0.80002, (1.9229, 18.9)),
    (-49.9721, 0.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 2.49157, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632288B2/example-1")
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
