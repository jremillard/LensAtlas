"""US9405095B2/example-3: camera lens, 9 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.63712, 14.331, (1.70154, 41.24)),  # 1
    (2014.52281, 0.133, None),
    (53.9351, 11.385, (1.71299, 53.87)),
    (68.84798, 2.906, None),
    (54.93004, 9.353, (1.8061, 33.27)),  # 5
    (64.00342, 1.854, None),
    (124.15715, 3.332, (1.84666, 23.78)),
    (29.33479, 23.493, None),
    (INF, 12.556, None),  # 9: stop
    (-27.90285, 2.013, (1.58144, 40.75)),  # 10
    (-2720.71456, 11.605, (1.71299, 53.87)),
    (-37.01591, 0.132, None),
    (255.17819, 4.433, (1.744, 44.78)),
    (-109.0286, 14.799, None),
    (162.9107, 11.555, (1.497, 81.54)),  # 15
    (-90.89983, 2.667, (1.84666, 23.78)),
    (-186.79591, 37.332, None),
    (INF, 1.333, (1.5168, 64.2)),
    (INF, 0.267, None),
    (INF, 1.733, (1.5168, 64.2)),  # 20
    (INF, 7.759, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405095B2/example-3")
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
