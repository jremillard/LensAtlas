"""US8508648B2/example-5: miniature camera lens, 4 elements, 3.612 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.612 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.04, 0.7425, (1.5247, 56.2)),
    (10.395, 0.1749, None),
    (4.48, 0.2797, (1.585, 30)),
    (2.753, 0.6125, None),  # 5
    (-1.508, 0.555, (1.5434, 56)),
    (-1.151, 0.1903, None),
    (0.728, 0.4327, (1.5247, 56.2)),
    (0.534, 0.5, None),
    (INF, 0.3, (1.51633, 64.1)),  # 10
    (INF, 0.9733, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.0, -2.896754e-02, -1.042e-01, 1.524755e-01, -1.632185e-01, 0.0, 0.0, 0.0),
    3: (0.0, -2.24312e-01, -2.895193e-04, 5.421253e-06, -3.314123e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.935142e-01, -9.87119e-02, 2.049768e-01, -4.948524e-02, 0.0, 0.0, 0.0),
    5: (3.458396, -1.718242e-01, -2.123249e-01, 5.809015e-01, -6.299274e-01, 3.369537e-01, -7.855216e-02, 0.0),
    6: (-21.83891, -9.955067e-02, 8.655396e-02, -7.216926e-02, -8.119747e-02, 3.160869e-01, -2.913983e-01, 8.115157e-02),
    7: (-0.8975433, -2.142795e-01, 7.806568e-01, -1.171224e+00, 8.201011e-01, -1.334767e-01, -1.090951e-01, 3.971503e-02),
    8: (-7.308702, -1.966497e-01, 1.203847e-01, -5.701863e-02, 1.987578e-02, -4.072236e-03, 3.397834e-04, 0.0),
    9: (-4.01449, -1.539383e-01, 9.334127e-02, -4.865596e-02, 1.752907e-02, -3.940954e-03, 4.915556e-04, -2.639107e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508648B2/example-5")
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
