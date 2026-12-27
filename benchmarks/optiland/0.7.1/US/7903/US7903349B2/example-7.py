"""US7903349B2/example-7: camera lens, 5 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.5 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.48, 2.0, (1.5503, 46.3)),  # 1
    (4.797, 2.22, None),
    (48.0, 2.2, (1.83849, 42.3)),
    (-7.324, 2.0, None),
    (3.869, 1.5, (1.82851, 43.4)),  # 5
    (11.21, 0.43, None),
    (INF, 0.29, None),  # 7: stop
    (20.15, 0.87, (1.92286, 18.9)),
    (2.547, 0.8, None),
    (7.659, 2.35, (1.81951, 44.4)),  # 10
    (-4.894, 3.28, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-7")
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
