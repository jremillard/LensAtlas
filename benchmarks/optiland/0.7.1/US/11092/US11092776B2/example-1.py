"""US11092776B2/example-1: wide-angle lens, 5 elements, 0.91 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 0.91 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (11.0833, 1.0, (1.743, 49.22)),
    (2.8975, 2.9725, None),
    (28.0, 0.5, (1.544, 55.86)),
    (1.8, 0.258, None),  # 5
    (5.937, 2.234, (1.661, 20.37)),
    (9.3708, 0.9405, None),
    (INF, 0.3216, None),  # 8: stop
    (2.1474, 1.8256, (1.593, 67)),
    (-1.8107, 0.05, None),  # 10
    (35.7629, 0.6778, (1.661, 20.37)),
    (15.384, 0.3339, None),
    (INF, 0.61, (1.517, 64.17)),
    (INF, 1.2597, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.252007e-03, -1.750921e-02, 7.968623e-03, -1.641113e-03, 1.647444e-04, -6.491633e-06),
    5: (-8.296859, 2.245371e-01, -9.348062e-02, 1.135399e-02, 0.0, 0.0, 0.0),
    6: (0.0, 1.090518e-01, 4.251684e-03, -1.501351e-02, 2.756414e-03, -2e-16, 0.0),
    7: (0.0, 1.068062e-01, 6.573617e-04, 2.197422e-02, 0.0, 0.0, 0.0),
    11: (0.0, -3.073312e-02, -1.547005e-01, 1.41918e-01, -9.514866e-02, 0.0, 0.0),
    12: (0.0, 1.514929e-02, -5.967331e-02, 2.155799e-02, -8.351687e-03, 1.537473e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092776B2/example-1")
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
