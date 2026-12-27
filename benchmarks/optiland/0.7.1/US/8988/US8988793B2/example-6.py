"""US8988793B2/example-6: miniature camera lens, 5 elements, 3.979 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.979 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.59, 0.6, (1.5346, 56)),  # 1: stop
    (-16.56, 0.06, None),
    (8.436, 0.32, (1.6142, 26)),
    (1.883, 0.335, None),
    (10.292, 0.473, (1.5346, 56)),  # 5
    (-167.773, 0.415, None),
    (-15.454, 0.4, (1.6142, 26)),
    (-17.008, 0.141, None),
    (1.471, 0.682, (1.5346, 56)),
    (1.217, 0.235, None),  # 10
    (INF, 0.3, (1.5163, 64.12)),
    (INF, 0.753, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.004e-04, -8.196e-06, 2.416e-02, -2.586e-02, 0.0, 0.0, 0.0),
    2: (0.0, -3.486e-02, 2.044e-01, -2.8e-01, 9.556e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.388e-01, 3.993e-01, -5.544e-01, 2.433e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.172e-01, 3.061e-01, -3.445e-01, 1.675e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.459e-01, 1.994e-01, -1.359e-01, 5.642e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.874e-01, 2.176e-01, -2.585e-01, 1.688e-01, -1.241e-02, -3.692e-02, 1.556e-02),
    7: (0.0, 1.025e-01, -1.608e-01, 8.611e-02, -2.751e-02, -4.373e-03, 1.437e-03, 2.803e-05),
    8: (0.0, -6.126e-02, 1.017e-01, -7.784e-02, 2.308e-02, -3.258e-03, 1.012e-04, 5.961e-05),
    9: (-3.38, -3.407e-01, 1.849e-01, -4.941e-02, -1.273e-04, 1.372e-03, 3.205e-04, -8.787e-05),
    10: (-3.76, -1.538e-01, 6.762e-02, -2.105e-02, 3.332e-03, -2.907e-04, 2.443e-05, -2.729e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8988793B2/example-6")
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
