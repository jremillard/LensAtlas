"""US9453988B2/example-20: camera lens, 6 elements, 4.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.52 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.6446, 0.9, (1.713, 53.9)),  # 1
    (3.6544, 3.49698, None),
    (11.777, 3.2, (1.883, 40.8)),
    (-7.8662, -0.1, None),
    (INF, 1.3183, None),  # 5: stop
    (-100.0113, 0.7, (1.6336, 23.6)),
    (3.826, 0.5, None),
    (12.8023, 2.1, (1.53114, 55.4)),
    (-4.2043, 0.18, None),
    (6.9458, 2.3, (1.53114, 55.4)),  # 10
    (-15.8253, 0.8, None),
    (-7.1423, 0.7, (1.6336, 23.6)),
    (INF, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.68157, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 2.5444635e-03, -3.6862842e-02, -1.9252974e-03, 9.3904882e-03, -2.8052481e-03, 2.6400828e-04, 0.0, 0.0),
    7: (-1.0, -5.557383e-03, -2.6237183e-02, -1.3483351e-02, 1.7887641e-02, -5.9332666e-03, 5.738973e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 3.8640978e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 1.0410642e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 6.4337595e-03, -7.1379361e-03, 1.1877928e-02, -6.3239661e-03, 1.4586679e-03, -1.3168741e-04, 0.0, 0.0),
    11: (0.0, -3.5602284e-04, -3.8071905e-03, -1.9214366e-03, 3.1669223e-03, -1.2081021e-03, 1.4524116e-04, 0.0, 0.0),
    12: (-1.0, -8.0726145e-03, 4.438904e-03, -4.398812e-03, 2.1650222e-03, -7.6617337e-04, 1.0781079e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-20")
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
