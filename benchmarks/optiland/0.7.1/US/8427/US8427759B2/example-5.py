"""US8427759B2/example-5: miniature camera lens, 3 elements, 3.628 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.628 / 3.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (0.822, 0.5, (1.5247, 56.2)),
    (1.689, 0.371, None),
    (-3.009, 0.3, (1.6142, 26)),
    (15.42, 0.7326, None),  # 5
    (1.62, 0.6, (1.6142, 26)),
    (1.38, 0.35, None),
    (INF, 0.3, (1.51633, 64.2)),
    (INF, 0.439, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.9364151, -1.986518e-01, 1.380496e-01, -4.78748e-01, -7.87217e+00, 0.0, 0.0, 0.0),
    3: (-3.087456, 4.160485e-01, -6.131399e-02, 6.229271e+00, -1.425891e+01, 5.609518e+01, 0.0, 0.0),
    4: (22.22221, -6.004975e-01, 2.685851e+00, -1.048226e+01, 2.188325e+01, -1.370214e+01, 0.0, 0.0),
    5: (0.0, -7.592701e-01, 3.334627e+00, -9.723934e+00, 1.684345e+01, -1.501855e+01, 5.845048e+00, 0.0),
    6: (-10.35886, -1.046718e-01, -3.007844e-01, 2.495829e-01, 1.103298e-01, -1.185574e-01, -1.270811e-01, 9.251858e-02),
    7: (-0.118299, -4.108258e-01, 7.541289e-02, -4.932627e-03, 5.622894e-03, -1.129859e-02, 3.010675e-03, -4.223644e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427759B2/example-5")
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
