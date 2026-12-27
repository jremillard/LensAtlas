"""US8913155B2/example-4: miniature camera lens, 5 elements, 4.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (2.37, 0.54, (1.53463, 56.22)),
    (-10.791, 0.1, None),
    (5.783, 0.32, (1.61417, 25.64)),
    (1.834, 0.27, None),  # 5
    (4.208, 0.41, (1.53463, 56.22)),
    (26.084, 0.75, None),
    (-2.058, 0.61, (1.53463, 56.22)),
    (-1.099, 0.37, None),
    (6.917, 0.62, (1.53463, 56.22)),  # 10
    (1.34, 0.75, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.133, 3.74182e-03, -5.38332e-03, -1.74089e-03, 0.0, 0.0),
    3: (-104.892, 7.62554e-03, 3.09561e-02, -4.55914e-02, 1.86478e-02, 0.0),
    4: (-44.64, -3.2984e-02, 1.41861e-01, -1.36131e-01, 4.51274e-02, 0.0),
    5: (-8.078, 1.27253e-02, 8.92795e-02, -8.14523e-02, 2.29761e-02, 0.0),
    6: (-50.577, 1.0305e-02, -3.04839e-02, 3.93565e-02, -1.141e-02, 0.0),
    7: (23.445, -1.96826e-02, 6.03505e-03, -1.33385e-02, 7.68778e-03, 0.0),
    8: (-0.44, -9.05605e-04, 9.89771e-04, 6.3607e-03, -3.53082e-03, -2.89391e-05),
    9: (-1.675, 1.44462e-02, -2.25241e-02, 9.92328e-03, 1.68107e-03, -7.91075e-04),
    10: (-263.448, -2.35713e-02, 1.46792e-03, 5.87665e-04, -8.69496e-05, 3.41047e-06),
    11: (-7.42, -3.00602e-02, 5.24587e-03, -7.6671e-04, 6.31754e-05, -2.03611e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8913155B2/example-4")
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
