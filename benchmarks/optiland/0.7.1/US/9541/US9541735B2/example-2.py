"""US9541735B2/example-2: miniature camera lens, 4 elements, 0.679 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.679 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.181, 1.852, (1.5438, 55.57)),  # 1
    (5.724, 2.312, None),
    (9.984, 0.904, (1.5438, 55.57)),
    (0.973, 2.66, None),
    (2.192, 1.475, (1.6142, 25.58)),  # 5
    (6.176, 0.468, None),
    (INF, 0.07, None),  # 7: stop
    (39.518, 0.904, (1.5438, 55.57)),
    (-0.827, 1.568, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.4681, -8.607e-05, -2.08e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.3945, -1.668e-03, 2.804e-06, -5.987e-07, 7.83e-08, -3.663e-09, 0.0),
    3: (2.906, 3.577e-03, -4.182e-04, 1.455e-05, -1.495e-07, -2.806e-09, 0.0),
    4: (-0.995, 7.645e-02, 7.663e-04, 7.659e-03, 5.291e-05, -1.967e-04, 0.0),
    5: (1.409, 1.569e-02, 2.914e-03, 2.313e-03, 2.647e-03, -6.132e-04, 0.0),
    6: (46.45, 1.237e-01, 1.467e-01, 4.567e-01, -1.948e+00, 2.483e+00, -1.278e-01),
    8: (0.0, -1.9e-01, -7.157e-01, -4.589e+00, -3.261e+00, 1.542e+02, -1.665e+02),
    9: (-0.8027, -3.969e-02, -5.662e-02, -1.053e-01, -1.67e-01, -2.172e-01, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541735B2/example-2")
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
