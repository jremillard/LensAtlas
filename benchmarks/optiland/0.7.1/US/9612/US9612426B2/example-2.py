"""US9612426B2/example-2: camera lens, 11 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.510284, 0.0471, (1.84666, 23.83)),  # 1
    (-22.964618, 0.0013, None),
    (0.521578, 0.1157, (1.59522, 67.74)),
    (2.125656, 0.0021, None),
    (0.495629, 0.1146, (1.48749, 70.23)),  # 5
    (0.547421, 0.0359, None),
    (1.823497, 0.016, (1.71736, 29.52)),
    (0.277157, 0.0571, None),
    (0.287194, 0.0848, (1.59522, 67.74)),
    (-1.507941, 0.014, (1.673, 38.15)),  # 10
    (0.287233, 0.0846, None),
    (INF, 0.0707, None),  # 12: stop
    (-0.356522, 0.0141, (1.84666, 23.83)),
    (1.517753, 0.0547, (1.92286, 20.88)),
    (-0.486478, 0.1311, None),  # 15
    (2.593858, 0.0755, (1.7725, 49.6)),
    (-0.666995, 0.0137, None),
    (0.935655, 0.1045, (1.618, 63.33)),
    (-0.471395, 0.0201, (1.62004, 36.26)),
    (1.812877, 0.3918, None),  # 20
    (INF, 0.0133, (1.5168, 64.2)),
    (INF, 0.0027, None),
    (INF, 0.0173, (1.5168, 64.2)),
    (INF, 0.0768, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9612426B2/example-2")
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
