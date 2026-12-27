"""US10935764B2/embodiment-2: miniature camera lens, 6 elements, 4.26 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.967, 0.46, (1.5449, 55.93)),
    (9.01, 0.04, None),
    (5.131, 0.216, (1.8467, 23.78)),
    (3.843, 0.406, None),  # 5
    (-4.003, 0.23, (1.6713, 19.24)),
    (-12.637, 0.081, None),
    (5.853, 0.485, (1.5352, 56.09)),
    (-19.093, 0.68, None),
    (10.495, 0.604, (1.5352, 56.09)),  # 10
    (-2.021, 0.759, None),
    (-1.979, 0.33, (1.7292, 54.68)),
    (6.961, 0.233, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21198, 1.2223e-02, 8.608e-03, -1.6711e-02, 1.8724e-02, -4.3302e-03, -1.9495e-03, 3.0442e-03),
    3: (-411.94, -9.8746e-03, -2.9976e-03, 2.9985e-02, -8.7876e-04, -1.0958e-02, 1.298e-02, -1.6897e-04),
    4: (-74.694, -3.115e-02, 5.5428e-03, 1.9274e-02, 9.9069e-03, -5.2027e-03, -7.6277e-03, 4.53e-03),
    5: (1.2675, -5.9321e-02, 3.126e-03, 1.1638e-02, -1.0591e-02, -7.361e-03, 7.7111e-03, -5.5357e-03),
    6: (11.475, -1.3746e-02, -3.878e-02, -5.5419e-03, 2.7582e-02, -1.351e-02, -3.2558e-02, 2.7609e-02),
    7: (89.584, -6.4278e-02, 3.2297e-02, 1.9087e-02, -1.6106e-02, 4.5135e-03, -2.7519e-03, 2.1876e-03),
    8: (-56.517, -1.1542e-01, 5.3499e-02, -3.1241e-03, -2.7471e-03, 1.0103e-04, 5.6029e-04, 1.1332e-05),
    9: (108.13, -9.1668e-02, -1.2228e-03, 1.9024e-03, 1.9573e-03, -1.0888e-03, -6.8364e-05, 5.82e-04),
    10: (0.0, -3.2781e-02, 5.3805e-03, -3.799e-03, 4.3697e-04, -5.9985e-05, -1.3391e-05, 6.7622e-06),
    11: (-0.36801, 4.2269e-02, 4.1181e-03, -1.9043e-03, 2.6861e-04, -2.1025e-06, 2.9616e-08, -2.0432e-07),
    12: (-4.6077, -4.0514e-02, 7.7484e-03, 9.7359e-05, -6.5294e-05, -6.8323e-06, 1.4109e-06, -5.2073e-08),
    13: (3.8237, -3.5975e-02, 3.916e-03, -2.6871e-04, 4.2614e-06, -4.4022e-06, 8.1034e-07, -4.025e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10935764B2/embodiment-2")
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
