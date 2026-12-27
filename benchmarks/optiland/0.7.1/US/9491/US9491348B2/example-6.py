"""US9491348B2/example-6: camera lens, 10 elements, 46.35 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 46.35 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2222.85, 1.0, (1.7433, 49.3)),  # 1
    (75.242, 3.58, None),
    (-41.57, 1.43, (1.75211, 25)),
    (76.896, 4.79, (1.910822, 35.3)),
    (-41.793, 0.1, None),  # 5
    (42.193, 1.0, (1.6727, 32.2)),
    (25.731, 6.75, (1.72903, 54)),
    (-84.678, 1.0, None),
    (INF, 3.5, None),  # 9: stop
    (1136.621, 1.0, (1.496997, 81.6)),  # 10
    (20.997, 15.76, None),
    (59.669, 5.0, (1.72903, 54)),
    (-41.511, 1.92, None),
    (33.735, 5.0, (2.001, 29.1)),
    (25.035, 4.85, None),  # 15
    (-59.23, 1.0, (1.69895, 30.1)),
    (34.704, 4.83, (1.496997, 81.6)),
    (-108.47, 13.89, None),
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.27634e-05, -6.19379e-09, 6.59861e-12, 2.8e-14),
    8: (0.0, -3.06369e-06, 5.58394e-09, 4.37443e-12, -7.35666e-15),
    12: (0.0, -3.42776e-06, -1.06471e-08, 5.8291e-11, -2.19697e-13),
    13: (0.0, 9.80429e-07, -2.22406e-08, 1.06206e-10, -3.39691e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-6")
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
