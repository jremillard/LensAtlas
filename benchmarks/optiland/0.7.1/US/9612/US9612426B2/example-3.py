"""US9612426B2/example-3: camera lens, 11 elements, 1 mm, f/1.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 1.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.924482, 0.0816, (1.84666, 23.83)),  # 1
    (2.650829, 0.049, None),
    (0.849021, 0.066, (1.59522, 67.74)),
    (1.944972, 0.0013, None),
    (0.56795, 0.0831, (1.59522, 67.74)),  # 5
    (0.744087, 0.035, None),
    (3.320346, 0.0386, (1.76182, 26.52)),
    (0.299526, 0.0182, None),
    (0.321067, 0.1062, (1.7725, 49.6)),
    (-0.636875, 0.014, (1.673, 38.15)),  # 10
    (0.313129, 0.084, None),
    (INF, 0.0855, None),  # 12: stop
    (-0.302898, 0.0141, (1.84666, 23.83)),
    (-1.014509, 0.0653, (1.92286, 20.88)),
    (-0.433587, 0.0703, None),  # 15
    (3.5771, 0.0845, (1.7725, 49.6)),
    (-0.615896, 0.0406, None),
    (1.628171, 0.0812, (1.59522, 67.74)),
    (-0.597712, 0.0193, (1.58144, 40.75)),
    (5.179977, 0.4532, None),  # 20
    (INF, 0.0133, (1.5168, 64.2)),
    (INF, 0.0027, None),
    (INF, 0.0173, (1.5168, 64.2)),
    (INF, 0.0784, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612426B2/example-3")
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
