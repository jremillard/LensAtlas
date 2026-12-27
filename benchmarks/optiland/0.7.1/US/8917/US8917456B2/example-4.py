"""US8917456B2/example-4: camera lens, 9 elements, 58.21 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 58.21 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.2298, 3.5, (1.72916, 54.7)),  # 1
    (177.7672, 0.1, None),
    (29.0, 4.0, (1.62041, 60.3)),
    (54.0982, 0.1, None),
    (17.6912, 4.13, (1.8061, 40.9)),  # 5
    (75.6007, 1.01, (1.72825, 28.5)),
    (13.0001, 4.2, None),
    (INF, 2.6, None),  # 8: stop
    (INF, 1.0, (1.62588, 35.7)),
    (18.0, 3.01, (1.497, 81.5)),  # 10
    (28.1242, 3.0, None),
    (23.4897, 2.12, (1.68893, 31.1)),
    (110.7714, 1.2, None),
    (-90.6983, 1.0, (1.804, 46.6)),
    (26.3971, 3.0, None),  # 15
    (37.1302, 4.8, (1.713, 53.9)),
    (-42.1003, 21.88, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 2.795101e-05, 3.712799e-07, -2.941544e-09, 1.312374e-10),
    13: (0.0, 4.010963e-05, 4.433925e-07, -5.119166e-09, 1.762382e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917456B2/example-4")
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
