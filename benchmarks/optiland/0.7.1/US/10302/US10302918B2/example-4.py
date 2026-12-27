"""US10302918B2/example-4: miniature camera lens, 6 elements, 0.93 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.93 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.915, 1.3, (1.58913, 61.25)),  # 1
    (3.497, 2.173, None),
    (7.875, 0.55, (1.54442, 56)),
    (0.89, 1.254, None),
    (3.326, 1.306, (1.64, 23.5)),  # 5
    (-66.597, 0.09, None),
    (INF, 0.72, None),  # 7: stop
    (2.961, 1.402, (1.54442, 56)),
    (-1.545, 0.04, None),
    (-1.804, 0.45, (1.64, 23.5)),  # 10
    (7.338, 0.05, None),
    (2.766, 1.905, (1.59201, 67.02)),
    (-2.08, 0.12, None),
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.06, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (6.862, 8.2714e-03, -6.5087e-03, 8.7721e-04, -4.7806e-05, 0.0, 0.0),
    4: (-3.4583, 5.0731e-01, -3.6609e-01, 3.0893e-01, -1.0788e-01, 0.0, 0.0),
    5: (2.1483, 3.2784e-02, 5.8456e-02, -7.1617e-02, 6.145e-02, -1.8807e-02, -2.7135e-03),
    6: (-15.0, 5.0127e-02, -9.6213e-02, 5.8326e-01, -1.2699e+00, 1.2755e+00, -5.0689e-01),
    8: (1.0073, 1.2513e-02, -5.249e-02, 6.7777e-02, -5.4449e-02, 2.3411e-02, -4.1237e-03),
    9: (-0.32127, -6.2004e-02, 7.7325e-02, -3.5078e-02, 6.349e-03, 5.1933e-04, 0.0),
    10: (-0.03989, -5.732e-02, 8.966e-02, -4.1341e-02, 2.6675e-03, 1.0593e-03, 5.6973e-04),
    11: (5.1259, 1.6899e-02, 1.0337e-02, -7.1811e-03, 1.0443e-03, 0.0, 0.0),
    12: (-0.26481, -2.0248e-02, -8.121e-04, 1.0733e-03, -1.1344e-04, 0.0, 0.0),
    13: (-5.3977, -3.955e-02, 1.4579e-02, -4.2134e-03, 6.1635e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10302918B2/example-4")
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
