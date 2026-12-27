"""US10295799B2/example-9: camera lens, 4 elements, 6.53 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.53 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.9457, 2.6, (1.90366, 31.31)),  # 1
    (INF, 0.45, None),
    (-4.9267, 0.8, (1.6336, 23.61)),
    (9.5363, 0.3, None),
    (INF, 0.7, None),  # 5: stop
    (-4.0654, 1.2667, (1.53114, 55.44)),
    (-3.6033, 0.1, None),
    (2.6831, 3.0, (1.53114, 55.44)),
    (10.0, 1.2, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 1.4702, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.0452221e-02, -5.7388605e-02, 1.0663396e-01, -1.075043e-01, 5.882293e-02, -1.2859451e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -1.0901124e-02, 6.9415689e-02, -1.4828762e-01, 1.4113558e-01, -6.4229675e-02, 8.8255463e-03, 5.7107579e-04, 5.52439e-04, 2.5426469e-04, -2.8465455e-06, -4.5501371e-05, -4.2558509e-05, -4.0366128e-05, 1.9250941e-07, -3.1548545e-06, 8.3160674e-06, 4.1153418e-06, -3.0135856e-06),
    7: (-1.0, -7.6815244e-02, 7.2239633e-02, -5.0261871e-02, 2.599657e-02, -1.3259914e-02, 3.245469e-03, 7.5417663e-05, 3.992836e-05, 1.0810583e-06, -9.0473242e-06, -7.0787836e-06, -4.0568879e-06, -1.2023945e-06, -5.9597771e-07, 2.8799753e-07, -1.5798352e-09, 1.1330945e-07, -2.6400901e-08),
    8: (0.1600226, -6.4725637e-02, 3.5467204e-02, -3.6237705e-03, -9.4296304e-03, 2.6495263e-03, 1.9101706e-04, 4.3314449e-05, -9.695134e-06, -3.0659033e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
