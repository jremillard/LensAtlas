"""US11906712B2/example-4: wide-angle lens, 6 elements, 0.422 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 7
EPD = 0.422 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.915, 0.45, (1.883, 40.7)),  # 1
    (1.001, 0.857, None),
    (INF, 2.732, (1.883, 40.7)),
    (INF, 0.1, None),
    (-2.411, 1.021, (1.9229, 18.9)),  # 5
    (-2.04, 0.05, None),
    (INF, 0.05, None),  # 7: stop
    (1.643, 1.379, (1.4387, 94.9)),
    (-1.169, 0.4, (1.9229, 18.9)),
    (-2.291, 0.05, None),  # 10
    (1.559, 1.02, (1.883, 40.7)),
    (-1.159, 0.4, (1.9229, 18.9)),
    (INF, 0.2, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.03, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906712B2/example-4")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
