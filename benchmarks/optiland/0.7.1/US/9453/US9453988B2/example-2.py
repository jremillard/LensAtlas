"""US9453988B2/example-2: camera lens, 6 elements, 4.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.56 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.0069, 0.80007, (1.58913, 61.1)),  # 1
    (2.7182, 2.0573, None),
    (10.3335, 4.26649, (1.804, 46.6)),
    (-5.1359, -0.1, None),
    (INF, 1.50674, None),  # 5: stop
    (-7.233, 0.75, (1.6336, 23.6)),
    (3.8299, 0.4, None),
    (4.9035, 2.5, (1.53114, 55.4)),
    (-10.3465, 0.22, None),
    (3.4476, 1.80006, (1.53114, 55.4)),  # 10
    (-535.131, 0.7, None),
    (-16.6369, 0.90008, (1.84666, 23.8)),
    (INF, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.61461, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 4.5799028e-03, -3.7035867e-02, 2.4720952e-03, 1.7250243e-02, -9.0086453e-03, 1.3915523e-03, 0.0, 0.0),
    7: (-1.0, -6.6492821e-04, -4.2272515e-02, 1.0027804e-02, 9.1877043e-03, -5.2056582e-03, 6.7816127e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, -3.5213113e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -3.4699256e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 6.8626524e-03, -1.0977517e-02, 3.7818998e-03, -7.8649204e-06, -3.3680932e-04, 5.603509e-05, 0.0, 0.0),
    11: (0.0, 2.3653613e-02, -2.4183039e-02, 1.862747e-02, -5.626632e-03, 4.5458382e-04, 4.3434307e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-2")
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
