"""US9541735B2/example-3: miniature camera lens, 4 elements, 0.626 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.626 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.424, 1.472, (1.5438, 55.57)),  # 1
    (5.702, 2.324, None),
    (9.991, 0.852, (1.5438, 55.57)),
    (1.015, 2.588, None),
    (2.193, 1.478, (1.6142, 25.58)),  # 5
    (6.423, 0.478, None),
    (INF, 0.061, None),  # 7: stop
    (23.806, 0.903, (1.5438, 55.57)),
    (-0.84, 1.584, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4276, -1.679e-03, -8.67e-07, -6.639e-07, 7.987e-08, -3.45e-09, 0.0),
    3: (2.937, 3.45e-03, -4.193e-04, 1.455e-05, -1.47e-07, -2.54e-09, 0.0),
    4: (-1.068, 7.515e-02, -4.103e-03, 8.355e-03, 3.959e-04, -1.212e-04, 0.0),
    5: (1.458, 1.636e-02, 4.456e-03, 2.394e-03, 2.706e-03, -5.899e-04, 0.0),
    6: (56.39, 1.363e-01, 1.682e-01, 4.825e-01, -1.939e+00, 2.452e+00, -4.488e-01),
    8: (0.0, -2.086e-01, -8.477e-01, -4.918e+00, -1.82e+00, 2.464e+02, 1.414e+03),
    9: (-0.826, -3.34e-02, -6.119e-02, -1.11e-01, -1.362e-01, -5.222e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541735B2/example-3")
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
