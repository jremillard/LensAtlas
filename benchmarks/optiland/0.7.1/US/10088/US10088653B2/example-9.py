"""US10088653B2/example-9: miniature camera lens, 5 elements, 3.06 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.06 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1802, None),  # 1: stop
    (1.0528, 0.4445, (1.53, 55.9)),
    (2.3783, 0.1986, None),
    (-395.9684, 0.2199, (1.54, 56.1)),
    (-21.0883, 0.2628, None),  # 5
    (-141.3412, 0.2414, (1.64, 23.5)),
    (5.4324, 0.2944, None),
    (3.5794, 0.6542, (1.54, 56.1)),
    (-1.2754, 0.26, None),
    (-0.791, 0.2422, (1.54, 56.1)),  # 10
    (-2129.6477, 0.189, None),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.3333, None),
    (INF, -0.010094, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2594, 1.0004e-01, 9.5026e-01, -7.7991e+00, 3.887e+01, -1.0987e+02, 1.6434e+02, -1.0102e+02),
    3: (-23.0258, 1.9437e-01, -3.0378e-01, -8.1276e-01, 7.0244e+00, -2.7642e+01, 3.9638e+01, -1.3109e+01),
    4: (97.4473, -2.7912e-01, 1.2868e+00, -1.439e+01, 7.5322e+01, -2.2306e+02, 3.3893e+02, -1.8368e+02),
    5: (164.8979, -2.0303e-01, -6.7207e-01, 8.7067e+00, -5.2996e+01, 1.7468e+02, -2.9375e+02, 2.1071e+02),
    6: (-86.3703, -6.4695e-01, 5.7521e-01, 5.9838e-01, -1.1169e+01, 3.6162e+01, -5.3075e+01, 3.0083e+01),
    7: (4.2096, -6.4195e-01, 1.0002e+00, -1.913e+00, 2.4726e+00, -1.5747e+00, 4.3981e-01, -4.4262e-02),
    8: (-5.864, -2.2797e-01, 2.1419e-01, -2.7544e-01, 1.4713e-01, -1.8368e-02, -6.1964e-03, 1.3254e-03),
    9: (-10.6692, -3.9375e-01, 7.2906e-01, -6.512e-01, 3.2069e-01, -8.8561e-02, 1.2699e-02, -7.3236e-04),
    10: (-1.1544, 2.2101e-01, -5.2639e-02, 6.1305e-03, -3.4212e-04, 8.5771e-06, -7.5264e-09, 8.5296e-09),
    11: (-83.8496, 1.3042e-02, -2.7313e-02, 6.3772e-03, -6.2344e-04, 2.7873e-05, -5.2283e-07, 2.697e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10088653B2/example-9")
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
