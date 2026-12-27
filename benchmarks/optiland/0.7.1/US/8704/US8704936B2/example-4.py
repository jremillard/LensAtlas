"""US8704936B2/example-4: miniature camera lens, 4 elements, 3.54 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.54 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.456, 0.55, (1.53463, 56.22)),
    (-6.897, 0.05, None),
    (-2258.8, 0.28, (1.61417, 25.64)),
    (2.235, 0.53, None),  # 5
    (-2.578, 0.55, (1.53463, 56.22)),
    (-1.151, 0.43, None),
    (-2318.621, 0.65, (1.53463, 56.22)),
    (1.718, 0.37, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.139, -2.03864e-02, 1.54881e-01, -5.45334e-01, 7.84512e-01, -3.81369e-01, 7.9711e-02, -2.49767e-01),
    3: (-103.695, 3.16688e-01, -9.40389e-01, 7.40155e-01, 1.04452e+00, -1.00527e+00, -6.19137e-01, -8.83722e-01),
    4: (9670017.87, 4.12487e-01, -1.02794e+00, 2.67605e-01, 2.26426e+00, 1.43647e-01, -6.50831e+00, 3.81163e+00),
    5: (-0.584, 1.72756e-01, -1.58103e-01, -4.02298e-01, 1.16951e+00, 5.44591e-01, -2.96841e+00, 1.59351e+00),
    6: (-8.186, -5.41989e-02, 2.49229e-02, -1.01353e-01, 1.10454e-01, -2.8234e-02, 0.0, 0.0),
    7: (-4.093, -1.8565e-01, 2.15409e-01, -2.61729e-01, 1.90441e-01, -4.56744e-02, 0.0, 0.0),
    8: (-9565019.263, -8.28243e-02, -5.75976e-03, 2.093e-02, -6.87118e-03, 9.50462e-04, -5.07049e-05, 0.0),
    9: (-6.491, -7.98649e-02, 2.47472e-02, -6.97247e-03, 1.1197e-03, -9.66188e-05, 4.17267e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704936B2/example-4")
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
