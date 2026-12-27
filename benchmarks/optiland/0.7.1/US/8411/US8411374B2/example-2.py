"""US8411374B2/example-2: miniature camera lens, 5 elements, 4.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (2.641, 0.77, (1.53368, 55.9)),
    (-6.951, 0.17, None),
    (11.891, 0.32, (1.6142, 25.59)),
    (2.044, 0.41, None),  # 5
    (6.552, 0.77, (1.53368, 55.9)),
    (-9.219, 0.52, None),
    (-2.586, 0.75, (1.53368, 55.9)),
    (-1.178, 0.57, None),
    (-6.217, 0.56, (1.53368, 55.9)),  # 10
    (2.099, 0.58, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.897, 9.37088e-03, -1.00458e-03, 2.75896e-03, 0.0, 0.0),
    3: (-160.384, 1.74714e-02, -3.14751e-03, 3.62813e-03, 0.0, 0.0),
    4: (34.466, -1.09321e-02, 4.45947e-03, -4.64501e-03, 6.44346e-04, 0.0),
    5: (0.088, -8.74463e-02, 5.0931e-02, -2.36496e-02, 3.95168e-03, 0.0),
    6: (0.0, -3.03462e-02, -3.32371e-03, 4.95235e-03, -2.82618e-04, 0.0),
    7: (0.0, -3.0071e-02, 1.58202e-02, -1.11251e-02, 2.5802e-03, 0.0),
    8: (0.77, -3.12677e-02, 4.48383e-02, -1.24677e-02, 2.40034e-03, -1.87309e-04),
    9: (-1.402, 2.39508e-02, -1.37276e-02, 6.80327e-03, -1.59985e-04, -1.35344e-04),
    10: (5.099, 1.71397e-02, -1.05561e-02, 1.20948e-03, 2.5881e-05, -2.9353e-06),
    11: (-9.742, -1.9408e-02, 2.38798e-03, -6.01021e-04, 7.14531e-05, -3.32052e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8411374B2/example-2")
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
