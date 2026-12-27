"""US8004777B2/example-9: miniature camera lens, 4 elements, 3.37 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.294, 0.88, (1.5305, 55.7)),
    (-2.63, 0.05, None),
    (5.205, 0.35, (1.632, 23.4)),
    (1.591, 0.57, None),  # 5
    (-3.902, 0.79, (1.5305, 55.7)),
    (-1.123, 0.24, None),
    (2.205, 0.4, (1.5305, 55.7)),
    (0.843, 0.6, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.389584, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.426143, -2.60659e-02, -5.10879e-02, 4.20774e-02, -4.83854e-02, 0.0),
    3: (-5.50299, -3.53091e-02, -3.5218e-02, 2.86581e-02, -2.69244e-02, 0.0),
    4: (-26.7865, -6.01801e-02, 5.92285e-02, -8.36401e-03, -1.80025e-04, 0.0),
    5: (-4.25797, 5.58734e-03, 4.35007e-02, -2.49291e-02, 1.13946e-02, 0.0),
    6: (3.13377, 3.79419e-02, -1.03506e-01, 1.24056e-01, -5.01954e-02, 0.0),
    7: (-2.04853, 1.66745e-02, -4.62444e-02, 1.91155e-02, 1.8207e-02, -6.53722e-03),
    8: (-29.9811, -1.84072e-01, 9.44057e-02, -2.75788e-02, 5.20127e-03, -4.43099e-04),
    9: (-5.06574, -1.20413e-01, 5.02273e-02, -1.59657e-02, 2.49403e-03, -1.43545e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-9")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
