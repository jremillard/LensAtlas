"""US11899280B2/table-3: camera lens, 12 elements, 25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-90.774, 1.2, (1.801, 34.97)),  # 1
    (27.804, 9.091, None),
    (47.504, 7.394, (1.72, 46.02)),
    (-40.398, 4.449, None),
    (24.335, 3.315, (1.859, 22.73)),  # 5
    (37.04, 0.351, None),
    (18.942, 5.655, (1.497, 81.54)),
    (-136.703, 0.8, (1.6134, 44.27)),
    (13.033, 5.655, None),
    (INF, 4.832, None),  # 10: stop
    (-15.908, 1.5, (1.8548, 24.8)),
    (35.459, 4.954, (1.497, 81.54)),
    (-18.095, 0.15, None),
    (55.112, 1.0, (1.801, 34.97)),
    (19.996, 5.734, (1.9053, 35.04)),  # 15
    (-33.259, 0.3, None),
    (19.042, 6.271, (1.4388, 94.94)),
    (-19.042, 1.0, (1.5174, 52.2)),
    (14.49, 3.615, None),
    (36.504, 2.785, (1.744, 44.79)),  # 20
    (325.761, 14.82, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11899280B2/table-3")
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
