"""US8970968B2/table-13: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 8.5 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.123, 0.8, (1.6968, 55.5)),  # 1
    (5.948, 2.538, None),
    (-16.881, 0.8, (1.59551, 39.2)),
    (8.29, 4.343, (1.883, 40.8)),
    (-23.576, 0.1, None),  # 5
    (8.55, 2.294, (1.7725, 49.6)),
    (-14.546, 0.8, (1.59551, 39.2)),
    (47.953, 1.747, None),
    (INF, 1.891, None),  # 9: stop
    (-7.882, 0.817, (1.76182, 26.6)),  # 10
    (6.3, 3.18, (1.75501, 51.2)),
    (-20.513, 1.271, None),
    (15.599, 2.109, (1.8061, 40.7)),
    (-22.666, 3.94, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 2.02, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.530898, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.481e-04, 2.089e-05, -1.062e-07),
    13: (0.0, -3.323e-04, 5.321e-06, 1.007e-07),
    14: (0.0, -1.224e-04, -4.211e-06, 2.702e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-13")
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
