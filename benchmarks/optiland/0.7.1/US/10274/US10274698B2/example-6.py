"""US10274698B2/example-6: camera lens, 21 elements, 51.847 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 51.847 / 2.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (1398.32322, 2.2, (1.48749, 70.24)),  # 1
    (63.1491, 1.263, None),
    (63.94753, 3.41, (1.80518, 25.42)),
    (99.22039, 6.256, None),
    (-196.6778, 2.2, (1.91082, 35.25)),  # 5
    (507.92605, 1.108, None),
    (283.91953, 6.515, (1.497, 81.54)),
    (-100.37626, 11.595, None),
    (101.55086, 2.3, (1.76145, 27.08)),
    (55.57878, 8.703, (1.497, 81.54)),  # 10
    (-980.01504, 0.12, None),
    (60.44557, 5.616, (1.68831, 56.95)),
    (184.29116, 1.005, None),
    (34.84783, 7.198, (1.48749, 70.24)),
    (-1109.89697, 1.459, None),  # 15
    (139.49273, 0.999, (1.72916, 54.68)),
    (25.1897, 5.819, None),
    (-47.30236, 1.0, (1.65809, 56.13)),
    (31.19045, 0.826, None),
    (34.13619, 4.473, (1.82291, 25.73)),  # 20
    (-202.48903, 3.237, None),
    (-54.52775, 0.999, (1.8026, 36.79)),
    (432.28336, 34.239, None),
    (INF, 1.549, None),  # 24: stop
    (142.28787, 1.77, (1.84667, 23.83)),  # 25
    (-835.73264, 0.2, None),
    (32.20887, 9.431, (1.53775, 74.7)),
    (-24.40195, 1.099, (1.88331, 27.02)),
    (-265.91809, 6.283, None),
    (-19293.77322, 3.946, (1.84667, 23.79)),  # 30
    (-38.72408, 1.0, None),
    (33.02507, 1.1, (1.95375, 32.32)),
    (18.89343, 8.055, (1.79062, 48.94)),
    (75.90285, 1.777, None),
    (-236.94405, 3.468, (1.43875, 94.66)),  # 35
    (-22.63119, 2.0, (1.91082, 35.25)),
    (33.63848, 15.942, None),
    (48.85612, 3.036, (1.88571, 29.49)),
    (273.66168, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),  # 40
    (INF, 24.611, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-6")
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
