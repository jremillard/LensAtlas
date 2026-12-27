"""US9632288B2/example-2: camera lens, 6 elements, 4.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.9924, 1.6, (1.9037, 31.3)),  # 1
    (3.5934, 1.49997, None),
    (28.6783, 2.2, (1.9037, 31.3)),
    (-8.5038, 2.8672, None),
    (INF, 0.3, None),  # 5: stop
    (24.0488, 0.85, (1.9229, 18.9)),
    (7.4118, 0.4, None),
    (INF, 2.25, (1.883, 40.8)),
    (-6.4263, 0.10724, None),
    (6.5803, 3.07272, (1.618, 63.3)),  # 10
    (-6.5869, 0.80286, None),
    (-5.7646, 0.65, (1.9229, 18.9)),
    (-111.3766, 0.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 2.20577, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632288B2/example-2")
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
