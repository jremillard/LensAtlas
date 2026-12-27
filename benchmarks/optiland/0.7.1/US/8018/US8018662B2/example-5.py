"""US8018662B2/example-5: miniature camera lens, 3 elements, 2.755 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.755 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.136, 0.435, (1.5247, 56.2)),
    (21.881, 0.4174, None),
    (-1.364, 0.28, (1.6142, 26)),
    (42.459, 0.2957, None),  # 5
    (0.773, 0.592, (1.5247, 56.2)),
    (1.173, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.02300818, -1.391323e-01, 4.194751e-01, -4.926605e+00, 1.386314e+01, -2.049117e+01, 0.0, 0.0),
    3: (0.0, -5.392317e-01, 2.460317e+00, -2.156797e+01, 8.275563e+01, -1.669028e+02, 1.29854e+02, 0.0),
    4: (0.0, -1.867897e+00, 1.037025e+01, -5.117494e+01, 1.744121e+02, -3.057382e+02, 2.117918e+02, 0.0),
    5: (0.0, -2.632083e+00, 1.22226e+01, -3.987763e+01, 8.906143e+01, -1.046172e+02, 5.00212e+01, 0.0),
    6: (-5.156252, -5.703766e-01, 4.540397e-01, -2.528004e-01, 1.0218e-01, -3.841394e-02, 3.092324e-02, -1.130705e-02),
    7: (-2.78563, -4.282945e-01, 2.568931e-01, -6.094984e-02, -7.551341e-02, 6.798319e-02, -2.065826e-02, 1.609322e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8018662B2/example-5")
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
