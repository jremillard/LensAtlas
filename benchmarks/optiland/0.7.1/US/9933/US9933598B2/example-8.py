"""US9933598B2/example-8: wide-angle lens, 6 elements, 3.42 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.42 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.551, 1.0, (1.804, 46.58)),  # 1
    (3.2415, 1.0806, None),
    (8.1024, 0.8, (1.51633, 64.14)),
    (4.1808, 0.5767, None),
    (8.8517, 1.1726, (1.834, 37.16)),  # 5
    (-51.6102, 1.8086, None),
    (INF, 1.0, None),  # 7: stop
    (-174.1857, 2.293, (1.755, 52.32)),
    (-5.9974, 1.488, None),
    (7.4624, 2.4769, (1.62041, 60.29)),  # 10
    (-4.381, 0.0, None),
    (-4.3811, 1.0, (1.92286, 18.9)),
    (-12.9492, 5.1607, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9933598B2/example-8")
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
