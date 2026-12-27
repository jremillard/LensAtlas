"""US8941930B2/example-2: miniature camera lens, 3 elements, 1.49 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.49 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.962, 0.417, (1.5351, 56.1)),  # 1: stop
    (-27.232, 0.242, None),
    (-0.646, 0.238, (1.5351, 56.1)),
    (-0.707, 0.141, None),
    (0.762, 0.458, (1.5351, 56.1)),  # 5
    (0.621, 0.19, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.191, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.67, 1.738e+00, -9.62e+00, 1.964e+01, 6.336e+01, -3.091e+02, 0.0, 0.0),
    2: (0.0, -3.948e-01, 1.677e+00, -4.194e+01, 1.39e+02, -1.68e+02, 0.0, 0.0),
    3: (-3.154, -2.334e-01, -3.102e+01, 3.822e+02, -2.281e+03, 8.09e+03, -1.62e+04, 1.3e+04),
    4: (0.0, -1.823e+00, 1.533e+01, -6.304e+01, 2.578e+02, -3.21e+02, -2.372e+02, 2.748e+02),
    5: (-21.01, -7.804e-01, 2.375e+00, -4.839e+00, 5.41e+00, -1.78e+00, -1.014e+00, 0.0),
    6: (-5.669, -5.298e-01, 9.53e-01, -1.072e+00, 2.967e-01, 4.616e-01, -3.891e-01, 7.646e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941930B2/example-2")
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
