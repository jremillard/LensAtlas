"""US10274698B2/example-8: camera lens, 21 elements, 46.017 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 46.017 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (395.08456, 2.0, (1.5168, 64.2)),  # 1
    (52.44829, 1.268, None),
    (51.43821, 4.112, (1.84661, 23.88)),
    (84.3972, 6.479, None),
    (-187.6137, 2.0, (1.83481, 42.72)),  # 5
    (168.80701, 2.422, None),
    (216.97549, 6.221, (1.497, 81.54)),
    (-90.71817, 8.728, None),
    (77.46538, 2.2, (1.84667, 23.79)),
    (45.20239, 8.952, (1.43875, 94.66)),  # 10
    (2396.89319, 0.121, None),
    (56.91142, 6.847, (1.72916, 54.68)),
    (616.18294, 11.112, None),
    (-234.30428, 1.201, (1.91082, 35.25)),
    (33.98105, 4.549, None),  # 15
    (-32.43369, 1.234, (1.497, 81.54)),
    (48.47752, 0.536, None),
    (52.65976, 3.798, (1.89286, 20.36)),
    (-287.80793, 1.21, (1.85478, 24.8)),
    (-526.1638, 24.682, None),  # 20
    (195.84851, 3.374, (1.95375, 32.32)),
    (-88.73565, 0.2, None),
    (123.00977, 5.157, (1.59282, 68.62)),
    (-40.94393, 1.2, (1.78472, 25.68)),
    (2424.86514, 13.468, None),  # 25
    (INF, 3.704, None),  # 26: stop
    (32.52003, 10.733, (1.43875, 94.66)),
    (-32.4225, 1.201, (1.734, 51.47)),
    (162.54442, 3.665, None),
    (208.51898, 4.669, (1.6668, 33.05)),  # 30
    (-43.30024, 1.613, None),
    (31.87117, 5.745, (1.603, 65.44)),
    (-109.55693, 1.2, (1.91082, 35.25)),
    (26.07226, 7.292, None),
    (45.56933, 2.566, (1.90366, 31.31)),  # 35
    (111.24945, 4.697, None),
    (-22.03449, 1.201, (1.48749, 70.24)),
    (-30.32928, 5.0, None),
    (INF, 2.0, (1.51633, 64.14)),
    (INF, 28.38, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274698B2/example-8")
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
