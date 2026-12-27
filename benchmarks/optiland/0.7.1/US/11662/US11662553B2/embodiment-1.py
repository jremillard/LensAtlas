"""US11662553B2/embodiment-1: miniature camera lens, 5 elements, 3.175 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.175 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.122, None),  # 1: stop
    (1.594, 1.232, (1.5444, 55.82)),
    (-29.552, 0.052, None),
    (-6.868, 0.219, (1.67, 19.39)),
    (17.475, 0.172, None),  # 5
    (6.61, 0.246, (1.67, 19.39)),
    (2.525, 0.183, None),
    (1.637, 0.506, (1.5661, 37.71)),
    (-3.607, 0.274, None),
    (-26.596, 0.263, (1.5346, 55.69)),  # 10
    (1.219, 0.25, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.409, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-11.745, 2.928e-01, 3.759e-01, -1.2432e+01, 1.0128e+02, -4.5818e+02, 1.2464e+03, -2.0232e+03, 1.806e+03, -6.8212e+02),
    3: (909.47, -9.6591e-02, -2.9339e+00, 2.435e+01, -1.2753e+02, 4.5505e+02, -1.0406e+03, 1.4531e+03, -1.1267e+03, 3.7038e+02),
    4: (-30.327, -1.0058e-01, -1.0334e+00, -8.51e-01, 4.8641e+01, -2.6494e+02, 7.5557e+02, -1.2458e+03, 1.1194e+03, -4.2481e+02),
    5: (288.13, 7.3556e-02, 6.0515e-01, -1.1581e+01, 7.9181e+01, -2.8781e+02, 6.1493e+02, -7.7536e+02, 5.3435e+02, -1.5506e+02),
    6: (44.788, -5.166e-01, 3.0659e+00, -1.6441e+01, 5.8984e+01, -1.3439e+02, 1.9245e+02, -1.698e+02, 8.554e+01, -1.9377e+01),
    7: (-56.208, -6.9236e-01, 3.0419e+00, -1.2121e+01, 3.3127e+01, -5.8005e+01, 6.4394e+01, -4.3985e+01, 1.6852e+01, -2.7654e+00),
    8: (-17.066, -1.9432e-01, 7.9856e-01, -2.3495e+00, 4.0093e+00, -4.4078e+00, 3.0137e+00, -1.2048e+00, 2.3845e-01, -1.267e-02),
    9: (1.2644, 4.62e-02, 2.8549e-01, -4.3818e-01, 2.5849e-01, -6.502e-02, -1.5119e-03, 4.8086e-03, -1.0557e-03, 7.7461e-05),
    10: (78.875, -6.9543e-01, 9.0953e-01, -7.5882e-01, 5.1103e-01, -2.6821e-01, 9.8796e-02, -2.3265e-02, 3.1161e-03, -1.8018e-04),
    11: (-8.7857, -3.3548e-01, 3.7338e-01, -3.095e-01, 1.813e-01, -7.5665e-02, 2.2067e-02, -4.2596e-03, 4.848e-04, -2.4341e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11662553B2/embodiment-1")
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
