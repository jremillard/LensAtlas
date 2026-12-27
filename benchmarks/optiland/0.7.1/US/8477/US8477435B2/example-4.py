"""US8477435B2/example-4: miniature camera lens, 4 elements, 4.764 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.764 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.435, 0.65, (1.5247, 56.2)),
    (30.28, 0.1, None),
    (4.19, 0.3, (1.6142, 26)),
    (1.5, 0.7, None),  # 5
    (-13.63, 0.45, (1.5847, 30)),
    (-5.68, 0.1, None),
    (155.0, 0.8, (1.5346, 56.3)),
    (-100.0, 0.2, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 1.6457, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.557264e-03, -2.939159e-02, 1.301751e-02, 1.301701e-01, -2.929961e-01, 1.418133e-01),
    3: (0.0, -1.975936e-01, 2.785038e-01, -1.397215e-02, -2.781911e-01, 3.551117e-02, 7.581697e-02),
    4: (0.0, -4.224099e-01, 8.417074e-01, -8.766306e-01, 5.49551e-01, -2.537399e-01, 5.335235e-02),
    5: (0.0, -3.085904e-01, 6.857857e-01, -5.15442e-01, -5.453786e-01, 1.606895e+00, -9.327949e-01),
    6: (0.0, -2.604538e-01, 5.333212e-01, -7.78092e-01, 5.195351e-01, -1.659964e-01, 0.0),
    7: (0.0, -2.493735e-01, 3.459725e-01, -2.662888e-01, 1.119992e-01, -1.953619e-02, 0.0),
    8: (0.0, -1.880089e-01, 9.282069e-02, -4.447643e-03, -6.306204e-03, 1.379567e-03, -6.846129e-05),
    9: (0.0, -4.798368e-02, -1.695288e-02, 9.261266e-03, -3.865081e-04, -9.596691e-04, 1.844111e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8477435B2/example-4")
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
