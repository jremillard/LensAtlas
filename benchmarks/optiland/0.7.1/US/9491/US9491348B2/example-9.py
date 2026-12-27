"""US9491348B2/example-9: camera lens, 9 elements, 53.54 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 53.54 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (-52.573, 2.07, (1.64769, 33.8)),  # 1
    (43.604, 9.46, (1.8042, 46.5)),
    (-60.717, 0.3, None),
    (33.327, 1.0, (1.69895, 30.1)),
    (18.167, 7.84, (1.772501, 49.5)),  # 5
    (114.039, 1.65, None),
    (-3178.208, 1.0, (1.497103, 81.6)),
    (22.185, 9.09, None),
    (INF, 6.5, None),  # 9: stop
    (54.219, 7.0, (1.851348, 40.1)),  # 10
    (-33.794, 0.1, None),
    (-48.908, 2.0, (1.487489, 70.4)),
    (35.179, 7.0, None),
    (387.823, 7.0, (1.603111, 60.7)),
    (-18.0, 1.0, (1.75211, 25)),  # 15
    (-207.854, 18.48, None),
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.81455e-06, -8.44455e-09, 5.44666e-11, -9.43732e-14),
    8: (0.0, -7.96957e-07, 2.48848e-08, -9.57745e-11, 5.76286e-13),
    10: (0.0, -8.27955e-08, -4.59458e-10, 5.58081e-12, 4.43279e-13),
    11: (0.0, 4.11916e-06, -3.79124e-09, 6.73757e-13, 4.57711e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-9")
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
