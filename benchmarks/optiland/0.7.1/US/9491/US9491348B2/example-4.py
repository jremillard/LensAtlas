"""US9491348B2/example-4: camera lens, 9 elements, 53.398 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 53.398 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (-36.469, 2.26, (1.592703, 35.4)),  # 1
    (30.379, 7.77, (1.72916, 54.7)),
    (-88.171, 0.1, None),
    (52.935, 2.86, (1.622625, 58.2)),
    (24.18, 8.79, (1.713, 53.9)),  # 5
    (-68.484, 1.71, None),
    (INF, 2.49, None),  # 7: stop
    (113.936, 1.0, (1.496997, 81.6)),
    (21.897, 14.07, None),
    (33.938, 8.97, (1.8042, 46.5)),  # 10
    (-27.291, 3.11, (1.56732, 42.8)),
    (31.535, 5.86, None),
    (341.46, 8.0, (1.497103, 81.6)),
    (-18.19, 1.0, (1.806099, 33.3)),
    (-122.488, 14.0, None),  # 15
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.88428e-06, -6.17691e-09, 8.07853e-12, -1.97496e-14),
    13: (0.0, -5.80852e-06, 8.21675e-09, -5.73313e-11, -2.89049e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
