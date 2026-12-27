"""US10634873B2/embodiment-8: miniature camera lens, 4 elements, 1.82 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 1000.0
STOP = 3
EPD = 1.82 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.086, 0.547, (1.634, 20.4)),  # 1
    (1.313, 0.164, None),
    (INF, 0.145, None),  # 3: stop
    (-2.887, 0.72, (1.617, 23.5)),
    (-0.908, 0.193, None),  # 5
    (-0.334, 0.313, (1.634, 20.4)),
    (-0.679, 0.03, None),
    (0.774, 0.782, (1.617, 23.5)),
    (2.881, 0.5, None),
    (INF, 0.21, (1.508, 64.2)),  # 10
    (INF, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1773, 2.0869e-01, 1.0093e-01, 1.9955e-01, 0.0, 0.0, 0.0),
    2: (4.2787, -9.8939e-02, -1.6956e-01, -4.9746e+00, 0.0, 0.0, 0.0),
    4: (14.436, -5.5609e-01, -1.1558e+00, -1.9035e-02, -5.522e+01, 0.0, 0.0),
    5: (-0.016411, -2.3617e-01, 1.5467e-01, -6.1069e+00, 2.7565e+01, -4.7288e+01, 2.9985e+01),
    6: (-2.0087, -1.8137e-01, -3.4733e+00, 1.4158e+01, -1.8049e+01, 9.0815e+00, -1.2211e+00),
    7: (-1.0909, 2.0326e-01, -9.9821e-01, 2.6426e+00, -2.92e+00, 1.2296e+00, 0.0),
    8: (-5.3036, 3.663e-02, -3.882e-02, -2.5734e-02, 3.706e-02, -1.3734e-02, 0.0),
    9: (-1.3323, -4.0908e-02, -2.404e-02, -4.7867e-02, 7.1935e-02, -3.5434e-02, 5.657e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10634873B2/embodiment-8")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
