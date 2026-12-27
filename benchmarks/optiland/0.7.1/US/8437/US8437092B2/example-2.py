"""US8437092B2/example-2: miniature camera lens, 5 elements, 3.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.92 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.683, 0.465, (1.531, 56)),  # 1: stop
    (6.069, 0.26, None),
    (4.307, 0.746, (1.531, 56)),
    (-2.951, 0.05, None),
    (5.465, 0.613, (1.632, 23)),  # 5
    (1.808, 0.499, None),
    (74.074, 1.117, (1.531, 56)),
    (-1.08, 0.45, None),
    (-0.873, 0.5, (1.531, 56)),
    (-1100.0, 0.1, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.455, -2.43e-02, -9.73e-03, 1.04e-02, -3.36e-03),
    2: (-11.0, -3.1e-02, -1.07e-02, 2.83e-02, -1.29e-02),
    3: (2.473, -3.44e-02, -3.29e-02, 3.25e-02, -2.76e-02),
    4: (-4.21, -3.21e-02, -1.96e-02, 1.07e-02, -1.09e-02),
    5: (-11.0, -4.82e-02, 2.05e-02, -7.3e-03, 3.55e-03),
    6: (-1.439, -6.67e-02, 2.52e-02, -9.94e-03, 3.69e-03),
    7: (9.0, -4.01e-02, 2.81e-02, -2.72e-02, 4.82e-03),
    8: (-4.056, -4.947e-02, 3.05e-02, -1.96e-02, 3.13e-03),
    9: (-3.744, 1.39e-01, -1.27e-01, 4.06e-02, -5.15e-03),
    10: (-11.0, 5.09e-02, -2.97e-02, 5.22e-03, -3.83e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8437092B2/example-2")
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
