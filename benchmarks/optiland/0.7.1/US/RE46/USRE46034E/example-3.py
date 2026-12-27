"""USRE46034E/example-3: miniature camera lens, 5 elements, 3.907 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.907 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.575, 0.55, (1.5247, 56.2)),
    (-7.276, 0.15, None),
    (-3.502, 0.3, (1.6142, 26)),
    (-19.883, 0.28, None),  # 5
    (-1.831, 0.28, (1.585, 29)),
    (-5.761, 0.36, None),
    (3.4, 0.85, (1.5247, 56.2)),
    (-1.611, 0.3, None),
    (-2.619, 0.33, (1.5247, 56.2)),  # 10
    (3.153, 0.3, None),
    (INF, 0.15, (1.51633, 64.12)),
    (INF, 0.9013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1709914, 1.904787e-02, -1.792465e-02, 0.0, 0.0),
    3: (7.046181, 2.542724e-03, -2.853682e-02, 0.0, 0.0),
    5: (134.1757, -2.342623e-02, 1.151604e-02, 0.0, 0.0),
    6: (-2.664785, -1.221495e-02, -4.16182e-02, -3.48028e-03, 4.7125e-02),
    7: (-10.07092, 3.857254e-03, 1.729519e-02, 1.721151e-02, 1.079714e-02),
    8: (-24.40426, -2.565446e-02, -8.232621e-03, -1.561612e-03, 6.144595e-03),
    9: (0.06497601, 1.149186e-01, -3.897702e-02, 1.270717e-02, 1.21004e-04),
    10: (1.994817, 3.657337e-02, -3.934563e-02, 1.507533e-02, -3.504426e-03),
    11: (0.03526177, -9.6524e-02, 7.275239e-03, -1.425736e-03, -3.842309e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46034E/example-3")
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
