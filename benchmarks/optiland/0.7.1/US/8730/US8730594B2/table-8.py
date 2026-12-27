"""US8730594B2/table-8: miniature camera lens, 4 elements, 2.407 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.407 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (1.828655, 0.54, (1.534622, 56.1603)),
    (-1.448327, 0.03, None),
    (-70.0, 0.29, (1.61422, 25.5765)),
    (1.536613, 0.508, None),  # 5
    (-3.017346, 0.581, (1.544135, 55.9763)),
    (-0.553742, 0.121, None),
    (-4.132343, 0.3, (1.534622, 56.1603)),
    (0.672351, 0.5, None),
    (INF, 0.145, (1.516798, 64.1983)),  # 10
    (INF, 0.1689028, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.097046, -1.87716e-01, -3.52317e-01, -2.92021e-01, -1.326514e+00, -4.37678e-01, 0.0, 0.0),
    3: (-18.516, -8.41805e-01, 1.3369839e+00, -1.708886e+00, -5.82648e-01, 8.575601e-01, 0.0, 0.0),
    4: (0.0, -2.61876e-01, 1.896679e-01, 1.2708499e+00, -1.769024e+00, 3.121499e-01, 0.0, 0.0),
    5: (-10.53838, 1.425138e-01, -2.78336e-01, 1.932812e-01, 1.0513113e+00, -1.808684e+00, 0.0, 0.0),
    6: (-121.5627, -6.8146e-01, 1.8590665e+00, -2.649019e+00, -5.87734e-01, 2.3180044e+00, 4.9996944e+00, -7.723394e+00),
    7: (-3.909484, -5.96883e-01, 1.164584e+00, -1.005769e+00, -3.3447e-02, 3.653742e-01, 2.763737e-01, -2.26011e-01),
    8: (0.0, -8.2771e-02, 4.51084e-02, -4.477e-03, 0.0, 0.0, 0.0, 0.0),
    9: (-7.159382, -1.97447e-01, 1.22276e-01, -7.4262e-02, 2.58038e-02, -4.979e-03, 4.232e-04, -6.72e-05),
    11: (-1.708886, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-8")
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
