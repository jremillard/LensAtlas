"""US12360337B2/table-16: telephoto lens, 5 elements, 19.89 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 19.89 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.703, 2.69, (1.544, 55.9)),  # 1
    (-18.5851, 0.1, None),
    (-251.7237, 0.79, (1.606, 26.9)),
    (5.6767, 0.42, None),
    (INF, 0.34, None),  # 5: stop
    (-118.1425, 0.81, (1.544, 55.9)),
    (-6.3415, 1.0, None),
    (-7.5454, 1.05, (1.534, 55.7)),
    (20.2331, 0.97, None),
    (6.4192, 1.86, (1.667, 19.2)),  # 10
    (7.1202, 7.86, None),
    (INF, 0.21, (1.516, 64.17)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.54098, -6.35039e-04, -3.027e-05, -7.04829e-06, 3.87992e-07, -5.48491e-08, 0.0),
    2: (0.0, 1.90422e-03, -3.54465e-04, -7.89345e-06, 4.85644e-06, -6.26364e-07, 2.99015e-08),
    3: (0.0, -3.30217e-03, 1.90263e-04, 1.39628e-05, -1.1788e-06, 1.73095e-08, 0.0),
    4: (-9.17616, 6.75319e-05, -5.28383e-04, 1.53743e-04, -1.37295e-05, 1.98346e-07, 8.27458e-08),
    6: (0.0, -3.00946e-03, -9.1819e-04, -3.64312e-06, 6.37312e-06, -6.48629e-07, 0.0),
    7: (0.0, -1.37506e-03, -4.02497e-04, -5.50299e-05, 1.20505e-05, -1.14095e-06, 0.0),
    8: (0.0, 1.4324e-02, -1.71188e-03, 1.1154e-04, 2.85063e-05, -8.51407e-06, 6.85648e-07),
    9: (0.0, 1.39351e-02, -1.25705e-03, 1.27421e-04, 4.02824e-06, -1.63329e-06, 0.0),
    10: (0.0, -3.51615e-03, 4.66557e-06, 2.04815e-05, 2.89661e-08, -1.90597e-07, 0.0),
    11: (0.0, -4.90333e-03, 1.2245e-04, -2.499e-06, 4.14364e-07, -7.58105e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12360337B2/table-16")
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
