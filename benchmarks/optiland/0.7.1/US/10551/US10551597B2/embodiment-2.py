"""US10551597B2/embodiment-2: camera lens, 6 elements, 6.08 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.08 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.66, 1.033, (1.5, 66)),  # 1
    (3.4, 4.029, None),
    (-3.61, 1.866, (1.88, 35)),
    (-4.88, 0.157, None),
    (INF, 0.181, None),  # 5: stop
    (12.3, 1.645, (1.51, 78)),
    (-9.62, 0.972, None),
    (5.88, 2.449, (1.79, 58)),
    (14.89, 0.415, (1.94, 22)),
    (4.16, 0.726, None),  # 10
    (6.32, 2.735, (1.67, 56)),
    (-50.27, 3.609, None),
    (INF, 0.8, (1.52, 54.5)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.191, -3.827e-04, -2.211e-05, -1.24e-05, 3.623e-07),
    12: (-173.83, -1.402e-06, -1.023e-04, -2.825e-06, -2.334e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551597B2/embodiment-2")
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
