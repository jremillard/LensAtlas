"""US8988793B2/example-4: miniature camera lens, 5 elements, 6.207 mm, f/3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.207 / 3.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.594, 0.899, (1.5346, 56)),  # 1: stop
    (-6.338, 0.049, None),
    (7.593, 0.407, (1.6142, 26)),
    (1.281, 0.475, None),
    (4.458, 0.592, (1.5346, 56)),  # 5
    (5.494, 0.618, None),
    (-3.959, 0.482, (1.6142, 26)),
    (-4.223, 0.192, None),
    (3.908, 0.852, (1.5346, 56)),
    (2.645, 0.235, None),  # 10
    (INF, 0.3, (1.5163, 64.12)),
    (INF, 1.001, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.075e-04, 6.187e-03, 1.284e-02, -4.704e-03, 0.0, 0.0, 0.0),
    2: (0.0, 1.53e-01, 1.715e-01, -4.549e-01, 2.515e-01, 0.0, 0.0, 0.0),
    3: (0.0, 4.82e-02, 2.777e-01, -5.954e-01, 2.648e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.467e-01, 4.135e-01, -5.821e-01, 2.475e-01, 0.0, 0.0, 0.0),
    5: (0.0, -8.933e-02, 1.622e-01, -6.379e-02, 2.913e-03, 0.0, 0.0, 0.0),
    6: (0.0, -7.999e-02, 1.406e-01, -2.176e-01, 2.425e-01, -1.261e-01, 2.61e-02, -1.113e-03),
    7: (0.0, 1.641e-01, -2.353e-01, 1.446e-01, -5.362e-02, -7.907e-03, 1.249e-02, -2.055e-03),
    8: (0.0, -2.186e-02, 3.785e-02, -4.121e-02, 1.436e-02, -3.702e-03, 1.329e-03, -1.831e-04),
    9: (-149.7, -3.066e-01, 1.696e-01, -4.33e-02, 2.012e-03, 8.54e-04, 1.332e-04, -5.106e-05),
    10: (-58.78, -1.709e-01, 7.618e-02, -2.994e-02, 9.138e-03, -1.841e-03, 1.982e-04, -9.281e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8988793B2/example-4")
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
