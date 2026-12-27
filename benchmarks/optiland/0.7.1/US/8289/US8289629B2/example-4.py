"""US8289629B2/example-4: miniature camera lens, 4 elements, 3.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 3.7 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7289, 0.88, (1.5283, 56.45)),  # 1
    (-3.3387, 0.1, (1.6402, 23.38)),
    (10.9103, 0.1, None),
    (INF, 0.14, None),  # 4: stop
    (-4.5087, 1.38, (1.5886, 30.21)),  # 5
    (-1.1318, 0.67, None),
    (-1.1891, 0.38, (1.6412, 23.9)),
    (10.2398, 0.3, None),
    (INF, 0.55, (1.5183, 64.14)),
    (INF, 0.3, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1608, 2.7771e-02, 1.1015e-02, 2.6909e-03, 0.0),
    2: (-18.3926, -7.7303e-02, 0.0, -9.1173e-03, 0.0),
    3: (54.3775, -8.2947e-03, -5.1992e-02, -1.207e-02, 0.0),
    5: (14.6735, -9.4106e-02, -4.5784e-02, -1.5287e-01, 0.0),
    6: (-2.2985, -8.9822e-02, 1.0786e-04, -7.1706e-03, 0.0),
    7: (-3.3189, -9.1252e-02, -1.2137e-03, 2.7849e-04, 0.0),
    8: (19.5857, -3.8961e-02, 6.1177e-03, -6.3729e-04, 4.8526e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8289629B2/example-4")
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
