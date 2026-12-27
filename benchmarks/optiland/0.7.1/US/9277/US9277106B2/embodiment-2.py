"""US9277106B2/embodiment-2: camera lens, 5 elements, 20.6 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 20.6 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1022.39, 1.14, (1.729, 54.04)),  # 1
    (-35.21, 1.06, None),
    (INF, 3.75, None),  # 3: stop
    (-6.33, 1.1, (1.689, 31.16)),
    (-21.32, 0.35, None),  # 5
    (-22.09, 4.0, (1.729, 54.67)),
    (-10.12, 0.2, None),
    (20.82, 4.5, (1.821, 42.71)),
    (-20.92, 1.2, None),
    (-137.97, 0.85, (1.847, 23.78)),  # 10
    (21.11, 18.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.4483e-04, -1.2417e-05, 1.7909e-07, -2.3036e-08),
    2: (0.0, -2.1682e-04, -1.0593e-05, -2.0068e-07, -9.3799e-09),
    4: (0.2059, -2.3613e-04, 5.5588e-06, -6.0342e-08, -1.2556e-08),
    5: (0.0, -4.1063e-04, 8.9373e-06, -2.0856e-07, 2.0976e-09),
    8: (1.5894, -9.6629e-05, 1.7726e-07, -1.8341e-09, 1.0548e-11),
    9: (0.0, 6.9063e-05, -2.7205e-07, 7.8691e-10, 1.224e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9277106B2/embodiment-2")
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
