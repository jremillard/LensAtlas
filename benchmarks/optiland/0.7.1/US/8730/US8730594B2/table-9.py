"""US8730594B2/table-9: miniature camera lens, 4 elements, 1.96 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.96 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (1.1004, 0.412, (1.5346, 56.2)),
    (-2.1278, 0.062, None),
    (-4.0183, 0.24, (1.6142, 25.6)),
    (1.5551, 0.161, None),  # 5
    (-4.0814, 0.513, (1.5441, 56)),
    (-0.3904, 0.02, None),
    (-85.0, 0.24, (1.5346, 56.2)),
    (0.4239, 0.225, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.41632937, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.511, 1.623e-01, -7.011e-01, 2.302e-01, -4.852e+01, 1.7e+02, 0.0, 0.0),
    3: (0.1503, -7.668e-01, -1.279e+00, 5.115e+00, -1.129e+01, 6.717e+01, 0.0, 0.0),
    4: (-29.66, -1.113e+00, -1.51e+00, 1.314e+01, -1.247e+00, 4.368e+01, 0.0, 0.0),
    5: (5.728, -4.084e-01, -6.651e-02, -1.706e+00, 5.534e+00, 8.884e+00, -5.674e+01, 0.0),
    6: (23.38, 4.453e-01, -4.017e-01, 2.886e+00, -4.203e+00, -7.417e+00, 4.262e+01, -7.124e+01),
    7: (-4.273, -8.588e-01, 2.081e+00, -2.287e+00, 5.416e+00, 3.477e+00, -3.846e+00, -1.944e+01),
    8: (0.0, -5.138e-01, -2.253e+00, 9.62e+00, -1.459e+01, 1.022e+01, -6.805e+00, 5.224e+00),
    9: (-6.928, -7.283e-01, 9.636e-01, -9.436e-01, 4.129e-01, 4.873e-02, -1.532e-01, 3.327e-02),
    11: (5.115, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-9")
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
