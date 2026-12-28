"""US8248715B2/example-9: camera lens, 6 elements, 1.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.45 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.1926, 1.0938, (1.755, 52.3)),  # 1
    (4.3916, 2.475, None),
    (INF, 0.8, (1.755, 52.3)),
    (3.4899, 1.6635, None),
    (-28.5642, 2.4, (1.9229, 20.9)),  # 5
    (-7.0607, 2.9498, None),
    (INF, 1.9004, None),  # 7: stop
    (11.7305, 2.8, (1.755, 52.3)),
    (-3.4584, 0.3502, None),
    (-2.9601, 1.0003, (1.9229, 18.9)),  # 10
    (-6.4556, 0.1, None),
    (5.5165, 2.2004, (1.713, 53.9)),
    (-177.1909, 2.3303, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8248715B2/example-9")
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
