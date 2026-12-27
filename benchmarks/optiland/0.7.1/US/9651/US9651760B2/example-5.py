"""US9651760B2/example-5: telephoto lens, 13 elements, 100 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 100 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (383.0355, 3.611, (1.48749, 70.24)),  # 1
    (-310.9583, 0.0556, None),
    (76.4886, 6.7446, (1.48749, 70.24)),
    (499.1253, 0.393, None),
    (58.9244, 8.6694, (1.497, 81.54)),  # 5
    (-169.4609, 2.7778, (1.788, 47.37)),
    (98.3216, 1.334, None),
    (50.7202, 2.7833, (1.788, 47.37)),
    (32.5176, 8.3335, (1.497, 81.54)),
    (-1421.9893, 5.59, None),  # 10
    (-190.1831, 5.187, (1.92286, 18.9)),
    (-113.8834, 4.4052, (1.48749, 70.24)),
    (31.9482, 11.76, None),
    (INF, 0.7945, None),  # 14: stop
    (34.6333, 2.2281, (1.883, 40.76)),  # 15
    (25.8206, 6.1211, (1.59522, 67.73)),
    (-92.5123, 2.1111, None),
    (81.4665, 8.1521, (1.84666, 23.88)),
    (122.508, 3.9411, (1.744, 44.79)),
    (16.6545, 8.3335, None),  # 20
    (19.91, 7.8228, (1.497, 81.54)),
    (38.0541, 12.6446, None),
    (INF, 1.1111, (1.51633, 64.14)),
    (INF, 3.3971, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9651760B2/example-5")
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
