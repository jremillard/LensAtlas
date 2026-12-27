"""US9223120B2/example-2: telephoto lens, 12 elements, 1 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.483355, 0.03612, (1.51633, 64.14)),  # 1
    (-0.951447, 0.02216, None),
    (0.911994, 0.04845, (1.497, 81.54)),
    (-0.862875, 0.01394, None),
    (-0.758797, 0.01143, (1.7725, 49.6)),  # 5
    (2.358861, 0.00057, None),
    (0.376329, 0.04778, (1.497, 81.54)),
    (4.080145, 0.0954, None),
    (-0.755944, 0.01593, (1.48749, 70.23)),
    (0.399307, 0.07083, (1.497, 81.54)),  # 10
    (-0.705602, 0.02391, None),
    (5.467318, 0.00845, (1.51823, 58.9)),
    (0.25668, 0.06728, None),
    (INF, 0.12233, None),  # 14: stop
    (0.357695, 0.02856, (1.43875, 94.93)),  # 15
    (-4.331607, 0.02281, None),
    (-3.181219, 0.0795, (1.834, 37.16)),
    (-0.523861, 0.04279, None),
    (-0.346828, 0.02805, (1.51742, 52.43)),
    (0.206569, 0.0933, None),  # 20
    (0.462404, 0.06355, (1.6968, 55.53)),
    (-0.186855, 0.02857, (1.54814, 45.79)),
    (2147.483648, 0.05713, None),
    (INF, 0.01314, (1.51633, 64.14)),
    (INF, 0.16742, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223120B2/example-2")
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
