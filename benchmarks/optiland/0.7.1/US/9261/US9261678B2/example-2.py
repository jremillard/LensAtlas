"""US9261678B2/example-2: camera lens, 16 elements, 1 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 1 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.556584, 0.3611, (1.7725, 49.6)),  # 1
    (14.140638, 0.0278, None),
    (3.052426, 0.1, (1.618, 63.33)),
    (1.301315, 0.8444, None),
    (3.095693, 0.0833, (1.80809, 22.76)),  # 5
    (1.218814, 0.2866, None),
    (13.671105, 0.0833, (1.497, 81.54)),
    (1.678148, 0.7411, None),
    (18.86077, 0.5555, (1.8061, 40.92)),
    (-1.059748, 0.0833, (1.71736, 29.52)),  # 10
    (-8.377437, 0.0167, None),
    (16.673103, 0.2111, (1.84661, 23.78)),
    (-5.345223, 0.4244, None),
    (-2.508076, 0.0833, (1.83481, 42.73)),
    (2.508076, 0.3055, (1.84139, 24.56)),  # 15
    (-3.005263, 0.1305, None),
    (INF, 0.2411, None),  # 17: stop
    (1.462289, 0.1389, (1.51633, 64.14)),
    (2.029938, 0.2795, None),
    (2.872447, 0.0833, (1.80518, 25.42)),  # 20
    (1.345336, 0.4, (1.497, 81.54)),
    (-5.805069, 0.0744, None),
    (2.145907, 0.0833, (1.80518, 25.42)),
    (1.454239, 0.0989, None),
    (2.828805, 0.5, (1.497, 81.54)),  # 25
    (-1.167795, 0.0833, (1.80518, 25.42)),
    (-2.751227, 0.0378, None),
    (27.543948, 0.2111, (1.72342, 37.95)),
    (-3.8583, 1.3888, None),
    (INF, 0.1278, (1.5168, 64.2)),  # 30
    (INF, 0.3709, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261678B2/example-2")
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
