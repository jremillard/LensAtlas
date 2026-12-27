"""US10101575B2/example-8: wide-angle lens, 5 elements, 0.48 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.48 / 2.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3, (1.883, 40.76)),  # 1
    (0.427, 0.52, None),
    (2.314, 0.3, (1.883, 40.76)),
    (0.65, 0.6, (1.62004, 36.26)),
    (-0.738, 0.02, None),  # 5
    (INF, 0.01, None),  # 6: stop
    (INF, 0.55, None),
    (1.578, 0.6, (1.72916, 54.68)),
    (-0.8, 0.2, (1.95906, 17.47)),
    (-2.029, 0.38, None),  # 10
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.0, (1.513, 64.01)),
    (INF, 0.5, (1.5051, 63.26)),
    (INF, -0.011515, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10101575B2/example-8")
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
