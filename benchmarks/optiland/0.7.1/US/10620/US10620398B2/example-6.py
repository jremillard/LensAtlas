"""US10620398B2/example-6: telephoto lens, 18 elements, 87.411 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 87.411 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (-42613.46503, 1.81, (2.001, 29.13)),  # 1
    (150.43643, 5.75, (1.59522, 67.73)),
    (-108.7566, 0.2, None),
    (199.50954, 3.75, (1.53775, 74.7)),
    (-281.05458, 0.2, None),  # 5
    (65.14853, 3.335, (1.72916, 54.68)),
    (208.4173, 4.506, None),
    (-139.92608, 2.51, (1.92286, 18.9)),
    (-79.38194, 1.35, (1.58313, 59.37)),
    (50.15777, 29.108, None),  # 10
    (INF, 32.235, None),  # 11: stop
    (39.10458, 3.044, (1.43875, 94.66)),
    (-153044.33907, 0.1, None),
    (45.96229, 1.09, (1.7495, 35.33)),
    (21.09491, 4.981, (1.497, 81.54)),  # 15
    (-128.19535, 3.257, None),
    (-37.41229, 1.06, (1.92286, 18.9)),
    (-77.84992, 3.5, (1.6968, 55.53)),
    (-35.01559, 2.0, None),
    (-588.62842, 1.03, (1.717, 47.93)),  # 20
    (16.84164, 3.1, (2.00069, 25.46)),
    (25.72039, 3.0, None),
    (-158.81605, 1.5, (1.65844, 50.88)),
    (126.96715, 4.0, None),
    (-40.69795, 1.09, (1.79952, 42.22)),  # 25
    (49.18899, 6.0, (2.001, 29.13)),
    (-38.64632, 0.1, None),
    (45.72938, 5.1, (1.755, 52.32)),
    (-85.05582, 4.0, None),
    (-40.5714, 1.15, (1.92286, 18.9)),  # 30
    (-133.57024, 28.411, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10620398B2/example-6")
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
