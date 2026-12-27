"""US8792186B2/example-1: miniature camera lens, 3 elements, 1.54 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.54 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.994, 0.43, (1.5351, 56.1)),  # 1: stop
    (-122.694, 0.327, None),
    (-1.105, 0.269, (1.5351, 56.1)),
    (-1.024, 0.045, None),
    (0.596, 0.267, (1.5351, 56.1)),  # 5
    (0.504, 0.27, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.452, 1.166e-01, 1.584e+00, -2.089e+01, 3.423e+01, -5.938e+02, 5.115e+03, 0.0),
    2: (0.0, 2.511e-01, -7.503e+00, 5.877e+00, 1.418e+01, 2.434e+02, -1.55e+03, 0.0),
    3: (-32.39, -3.275e-01, 5.472e+00, -9.507e+01, 4.654e+02, -1.601e+03, 2.496e+03, -1.178e+03),
    4: (0.901, 1.547e+00, -4.148e+00, -1.371e+00, 1.103e+01, 9.838e+00, 1.64e+01, -2.127e+01),
    5: (-1.707, -1.048e+00, -6.193e-01, 6.707e-01, 2.123e+00, -8.898e-01, -1.673e+00, 4.821e-01),
    6: (-1.629, -1.271e+00, 1.2e+00, -5.576e-01, -9.666e-02, -1.333e-01, 5.41e-01, -3.105e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8792186B2/example-1")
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
