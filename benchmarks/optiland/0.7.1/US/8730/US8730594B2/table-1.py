"""US8730594B2/table-1: miniature camera lens, 4 elements, 4.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.375232, 0.645017, (1.52512, 56.2669)),  # 1: stop
    (-6.06052, 0.04, None),
    (-10.8074, 0.3, (1.61422, 25.5765)),
    (2.654898, 0.78429, None),
    (-1.55531, 0.692462, (1.544135, 55.9763)),  # 5
    (-1.02748, 0.076694, None),
    (-800.0, 0.763843, (1.52512, 56.2669)),
    (1.878875, 0.5, None),
    (INF, 0.3, (1.516798, 64.1983)),
    (INF, 0.852534, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.64e-03, -4.01e-03, -1.0776e-01, 2.04907e-01, -2.4302e-01, 0.0, 0.0),
    2: (0.0, 1.45123e-01, -4.1024e-01, 1.41955e-01, 3.1407e-01, -4.2716e-01, 0.0, 0.0),
    3: (0.0, 2.26098e-01, -4.7153e-01, 3.22264e-01, 2.65614e-01, -6.8757e-01, 0.0, 0.0),
    4: (6.006, 1.17334e-01, -7.92e-02, -5.889e-02, 4.34044e-01, -3.1768e-01, 0.0, 0.0),
    5: (0.0, -2.188e-02, -1.6725e-01, 1.29352e-01, 6.4207e-02, -3.881e-02, 0.0, 0.0),
    6: (-0.68783, 1.03207e-01, -1.0095e-01, 7.2328e-02, 9.919e-03, -1.616e-02, 0.0, 0.0),
    7: (0.0, -1.0929e-01, 8.5317e-02, -3.104e-02, 4.488e-03, 6.34e-04, -3.6e-04, 4.16e-05),
    8: (-12.101, -8.65e-02, 4.3088e-02, -1.89e-02, 5.45e-03, -9.5e-04, 8.89e-05, -3.6e-06),
    10: (0.141955, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-1")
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
