"""US8792186B2/example-4: miniature camera lens, 3 elements, 1.73 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.73 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.305, 0.276, (1.5351, 56.1)),  # 1: stop
    (-86.999, 0.631, None),
    (-1.405, 0.305, (1.5351, 56.1)),
    (-1.15, 0.022, None),
    (0.548, 0.326, (1.5351, 56.1)),  # 5
    (0.437, 0.3, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.927, 2.461e-01, -6.897e+00, 5.891e+01, 9.943e+01, -5.471e+03, 2.559e+04, 0.0),
    2: (-1245000.0, 4.4e-01, -1.67e+01, 1.657e+02, -6.387e+02, -9.623e+02, 8.377e+03, 0.0),
    3: (-53.05, 3.366e-01, 5.933e+00, -8.845e+01, 4.947e+02, -1.536e+03, 2.553e+03, -1.753e+03),
    4: (1.151, 1.026e+00, -1.935e+00, -3.335e-01, 3.293e+00, 1.484e+00, 1.349e+01, -2.044e+01),
    5: (-2.634, -8.484e-01, -1.863e-01, 2.161e-01, 1.638e+00, -3.777e-01, -1.613e+00, 7.106e-01),
    6: (-2.189, -9.167e-01, 9.765e-01, -4.123e-01, -6.348e-02, -2.245e-01, 4.761e-01, -1.999e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8792186B2/example-4")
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
