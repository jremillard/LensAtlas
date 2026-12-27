"""US9285568B2/example-13: miniature camera lens, 6 elements, 3.907 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.036, 0.617, (1.5305, 55.7)),  # 1: stop
    (-19.698, 0.04, None),
    (-10.584, 0.636, (1.697, 55.5)),
    (-2.219, 0.04, None),
    (-54.977, 0.2, (1.6504, 21.54)),  # 5
    (2.201, 0.46, None),
    (-2.193, 0.284, (1.5305, 55.7)),
    (-3.111, 0.04, None),
    (3.415, 0.4, (1.6504, 21.54)),
    (8.673, 0.845, None),  # 10
    (2.264, 0.4, (1.5305, 55.7)),
    (1.073, 0.198, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.92312, 1.43454e-02, -4.9417e-02, -1.66782e-02, -7.63018e-03, 0.0),
    2: (30.0, -2.14634e-03, -6.25718e-02, 1.85217e-02, -1.20153e-02, 0.0),
    3: (30.0, 8.14131e-02, -1.73096e-02, 3.56222e-02, -2.15312e-02, 0.0),
    4: (-26.6702, -2.7994e-02, 2.81998e-02, -3.5318e-03, -2.36888e-02, 8.84415e-03),
    5: (28.9344, -6.77694e-02, -1.46951e-02, 3.28813e-02, -1.29543e-02, 6.5932e-03),
    6: (-30.0, -3.28588e-03, -1.34658e-02, 4.20583e-02, -8.16493e-03, 1.21856e-02),
    7: (-4.76179, 1.74541e-02, 2.04075e-02, -9.25825e-03, 1.40868e-02, -4.95426e-03),
    8: (0.977771, 2.54669e-03, 5.64376e-02, 2.08136e-03, 1.67207e-03, -3.51698e-03),
    9: (-12.2708, -3.88474e-02, 1.62956e-02, -5.64439e-03, 2.33083e-03, -7.04525e-04),
    10: (-30.0, -1.48634e-02, -9.56957e-03, 8.11631e-03, -1.95816e-03, 2.38205e-05),
    11: (-30.0, -2.23193e-01, 4.72656e-02, 3.71893e-03, -3.50924e-03, 4.79009e-04),
    12: (-7.24057, -9.80454e-02, 2.77524e-02, -6.45708e-03, 9.90447e-04, -8.08914e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-13")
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
