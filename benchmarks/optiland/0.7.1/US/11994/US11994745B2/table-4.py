"""US11994745B2/table-4: camera lens, 11 elements, 25.01 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 25.01 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-87.554, 1.2, (1.801, 34.97)),  # 1
    (27.045, 9.108, None),
    (46.478, 6.975, (1.72, 46.02)),
    (-39.323, 4.43, None),
    (25.549, 2.901, (1.859, 22.73)),  # 5
    (39.096, 0.732, None),
    (20.221, 6.593, (1.497, 81.54)),
    (-46.742, 1.0, (1.6134, 44.27)),
    (13.281, 4.92, None),
    (INF, 5.989, None),  # 10: stop
    (-14.797, 1.0, (1.8548, 24.8)),
    (43.598, 4.863, (1.497, 81.54)),
    (-16.653, 0.15, None),
    (45.138, 4.288, (1.9053, 35.04)),
    (-31.266, 0.3, None),  # 15
    (18.547, 6.064, (1.4388, 94.94)),
    (-18.547, 1.0, (1.5174, 52.2)),
    (13.996, 3.957, None),
    (36.605, 2.743, (1.744, 44.79)),
    (235.499, 14.814, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11994745B2/table-4")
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
