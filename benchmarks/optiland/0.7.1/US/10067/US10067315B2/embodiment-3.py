"""US10067315B2/embodiment-3: wide-angle lens, 5 elements, 1.083 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.083 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.145, 1.216, (1.583, 59.4)),  # 1
    (3.931, 2.146, None),
    (-9.998, 1.128, (1.535, 55.7)),
    (1.16, 0.318, None),
    (1.755, 1.303, (1.636, 23.9)),  # 5
    (-10.05, 0.511, None),
    (INF, 0.413, None),  # 7: stop
    (5.078, 2.001, (1.535, 55.7)),
    (-1.024, 0.1, None),
    (2.241, 0.519, (1.535, 55.7)),  # 10
    (1.36, 0.529, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.517, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-23.663, -2.0451e-04, -1.182e-04, -1.8778e-06, 3.7222e-06, -2.1427e-07),
    4: (-0.51448, -6.1321e-02, -2.0224e-02, 7.3503e-04, 2.1153e-04, -4.0696e-04),
    5: (-0.065738, 4.1613e-03, -1.3477e-02, -2.0063e-03, 1.141e-03, -1.7308e-04),
    6: (-17.714, 6.97e-02, -1.01e-01, 1.249e-01, -8.0046e-02, 1.8096e-02),
    8: (-59.58, 1.6688e-02, 2.0785e-03, -6.9256e-03, 1.9944e-03, -6.2233e-05),
    9: (-1.2795, -9.2826e-03, 6.3432e-03, 5.0546e-04, 2.7226e-04, -6.2233e-05),
    10: (-23.073, -2.4554e-02, -3.2399e-03, -7.2507e-05, -4.1094e-05, 7.8409e-05),
    11: (-8.3611, -1.7709e-03, 1.1321e-03, -1.5733e-03, -1.5623e-04, 6.2233e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10067315B2/embodiment-3")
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
