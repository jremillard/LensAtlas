"""US11086101B2/example-2: wide-angle lens, 11 elements, 6.235 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 6.235 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.00601, 2.099, (1.7725, 49.6)),  # 1
    (10.57761, 2.931, None),
    (19.51459, 1.647, (1.85025, 30.05)),
    (10.38297, 2.999, None),
    (114.17207, 1.94, (1.804, 46.58)),  # 5
    (14.94225, 5.151, None),
    (20.80895, 4.798, (1.72916, 54.68)),
    (-20.80895, 2.0, None),
    (27.54248, 1.153, (1.8515, 40.78)),
    (8.26018, 3.118, None),  # 10
    (21.41521, 2.012, (1.84666, 23.78)),
    (327.02495, 3.1, None),
    (INF, 7.271, None),  # 13: stop
    (69.62238, 3.459, (1.72, 43.69)),
    (-16.39164, 0.297, None),  # 15
    (23.65244, 0.9, (1.58144, 40.75)),
    (11.48962, 0.527, None),
    (16.91028, 5.445, (1.618, 63.33)),
    (-9.84137, 0.9, (1.89286, 20.36)),
    (-61.61543, 0.55, None),  # 20
    (1061.10716, 2.3, (1.72916, 54.68)),
    (-31.93063, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.361, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11086101B2/example-2")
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
