"""US8068289B2/example-1: camera lens, 11 elements, 25 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 25 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.476, 2.8, (1.6968, 55.5)),  # 1
    (34.237, 7.2, None),
    (231.2, 2.3, (1.6968, 55.5)),
    (36.544, 5.48, None),
    (152.788, 5.38, (1.79952, 42.2)),  # 5
    (-73.268, 2.87, None),
    (52.697, 3.5, (1.84666, 23.8)),
    (125.863, 1.7, (1.43875, 95)),
    (25.66, 7.1, None),
    (INF, 7.48, None),  # 10
    (55.654, 7.3, (1.804, 46.6)),
    (-44.368, 2.0, None),
    (-160.594, 1.48, (1.7552, 27.5)),
    (83.004, 3.13, None),  # 14: stop
    (INF, 8.68, None),  # 15
    (-17.472, 1.5, (1.84666, 23.8)),
    (42.214, 6.75, (1.603, 65.4)),
    (-26.911, 0.15, None),
    (-160.623, 6.0, (1.43875, 95)),
    (-24.626, 0.15, None),  # 20
    (-273.831, 7.25, (1.73, 26)),
    (-30.409, 40.429413, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 1.29928e-05, 9.54236e-09, -1.36553e-10, 3.48384e-13),
    19: (0.0, 3.56049e-07, -3.33936e-08, 7.24902e-11, -3.40933e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8068289B2/example-1")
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
