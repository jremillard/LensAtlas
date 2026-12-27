"""US9541735B2/example-5: miniature camera lens, 4 elements, 0.744 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.744 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.134, 2.5, (1.5438, 55.57)),  # 1
    (4.902, 2.811, None),
    (-15.401, 0.996, (1.5438, 55.57)),
    (1.052, 1.2, None),
    (2.126, 1.53, (1.6142, 25.58)),  # 5
    (6.536, 0.514, None),
    (INF, 0.046, None),  # 7: stop
    (24.196, 0.952, (1.5346, 56.16)),
    (-0.824, 1.855, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3987, -2.061e-03, -2.307e-05, -1.11e-06, 8.778e-08, -5.933e-09, 0.0),
    3: (0.0, 4.149e-03, -4.07e-04, 1.467e-05, -1.549e-07, -2.619e-09, 3.365e-10),
    4: (-1.1, 8.604e-07, -6.471e-03, 7.255e-03, 4.529e-04, -2.496e-05, 1.957e-05),
    5: (1.45, 2.769e-07, 4.121e-03, 2.481e-03, 2.742e-03, -6.073e-04, 3.038e-05),
    6: (60.48, 1.422e-01, 1.738e-01, 3.796e-01, -1.921e+00, 3.264e+00, -9.407e-02),
    8: (0.0, -1.881e-01, -4.987e-01, -4.318e+00, -1.606e+01, 2.056e+02, 4.198e+03),
    9: (-0.8426, -2.977e-02, -7.484e-02, -3.769e-02, 6.827e-04, 2.233e-01, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541735B2/example-5")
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
