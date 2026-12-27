"""US8670192B2/example-18: camera lens, 5 elements, 4.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.4407, 1.196, (1.48749, 70.2)),  # 1
    (3.276, 1.9991, None),
    (5.7789, 3.486, (1.755, 52.3)),
    (-7.6982, 0.0844, None),
    (INF, 1.7836, None),  # 5: stop
    (-4.3468, 0.7, (1.61396, 25.5)),
    (5.8513, 0.15, None),
    (5.7096, 1.8566, (1.53389, 56)),
    (-5.8467, 0.2, None),
    (4.8518, 1.4002, (1.53389, 56)),  # 10
    (317.78, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.8208, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.6844785e-04, -7.585332e-04, -6.6426729e-04, -1.3533735e-04, 4.3079874e-05, 4.1654509e-05, -3.3789136e-05, -7.2526843e-06),
    7: (-1.0, 7.0185338e-04, -9.0933989e-04, 1.0256076e-04, 1.8259186e-04, -5.55112e-05, -1.8194937e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.0649616e-04, 3.6065443e-03, 3.1934651e-05, -2.7835748e-05, -3.1609953e-06, 7.7356887e-06, -1.5324902e-05, 3.8865615e-06),
    9: (-6.247, -3.2246333e-03, -1.1898333e-03, -9.3408724e-05, 2.2570536e-04, -1.9686644e-05, 5.4148567e-05, 0.0, 0.0),
    10: (-1.0, -2.119781e-03, 3.0189441e-04, 6.4734432e-05, 9.5909049e-06, -9.249499e-06, 4.4304458e-07, 0.0, 0.0),
    11: (-1.0, 1.0659509e-03, 8.2790745e-05, 8.2858011e-05, -5.8983724e-05, -4.7543481e-05, 1.366593e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-18")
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
