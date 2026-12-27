"""US9453988B2/example-5: camera lens, 6 elements, 4.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.9955, 0.9, (1.755, 52.3)),  # 1
    (3.6551, 2.79976, None),
    (7.9209, 3.80004, (1.83481, 42.7)),
    (-7.8101, 0.2, None),
    (INF, 0.8001, None),  # 5: stop
    (-4.8193, 1.2705, (1.6336, 23.6)),
    (131.9058, 2.0, (1.53114, 55.4)),
    (-4.2259, 0.22002, None),
    (6.9079, 2.85495, (1.53114, 55.4)),
    (-3.83, 1.10002, (1.6336, 23.6)),  # 10
    (29.9979, 1.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 1.86903, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -9.5471146e-04, -2.9092858e-03, -5.5037828e-04, 2.9282939e-04, 1.6364959e-04, 4.2920124e-06, -2.01401e-05, -6.5075978e-07),
    7: (-4.1504, -1.6904817e-02, -9.9659199e-03, -1.2175942e-03, 7.3771743e-04, 1.3364769e-03, 4.0298565e-04, -3.4438961e-04, 3.9939404e-05),
    8: (0.0, 0.0, 5.6374772e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -9.0740695e-04, -9.2729786e-04, -2.1192793e-03, 1.4498944e-03, -4.1873995e-04, 5.7840005e-05, 0.0, 0.0),
    10: (-1.0, -2.4351784e-02, 3.6806225e-02, -1.8341991e-02, 5.870869e-03, -1.1283225e-03, 3.9903254e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
