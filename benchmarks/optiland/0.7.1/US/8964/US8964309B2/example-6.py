"""US8964309B2/example-6: miniature camera lens, 5 elements, 3.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.22, None),  # 1: stop
    (1.8, 0.48, (1.53048, 55.71)),
    (-14.276, 0.12, None),
    (INF, 0.3, (1.63415, 23.96)),
    (2.507, 0.32, None),  # 5
    (3.034, 0.42, (1.53048, 55.71)),
    (8.897, 0.64, None),
    (-8.753, 0.52, (1.53048, 55.71)),
    (-1.1, 0.4, None),
    (-2.34, 0.31, (1.53048, 55.71)),  # 10
    (1.69, 0.55, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.22, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.067, -3.50455e-04, 8.68103e-04, 8.13173e-03, 5.69973e-03, 0.0, 0.0),
    3: (0.0, 8.62722e-03, 1.34334e-01, -1.8721e-01, 1.01351e-01, 0.0, 0.0),
    4: (0.0, -5.94061e-02, 3.07008e-01, -4.35985e-01, 2.06172e-01, 0.0, 0.0),
    5: (-17.833, 1.09434e-02, 1.59267e-01, -2.14241e-01, 7.38729e-02, 7.20984e-03, 0.0),
    6: (-42.997, 2.22929e-02, -1.30598e-01, 1.26249e-01, -3.38963e-02, -3.04189e-03, 0.0),
    7: (-0.996, -9.07469e-02, 2.63975e-02, -5.99227e-02, 4.26996e-02, -1.4467e-03, 0.0),
    8: (0.0, -4.69184e-02, 4.17564e-03, 1.75578e-02, -2.83279e-02, 7.97082e-03, 0.0),
    9: (-4.1, -9.99272e-02, 7.52981e-02, -2.13141e-02, 4.10666e-03, -5.47711e-04, 0.0),
    10: (-6.58, -7.55503e-02, 2.32771e-02, 3.40373e-04, -7.7985e-04, 9.01527e-05, -2.69832e-06),
    11: (-12.889, -6.87856e-02, 2.63312e-02, -8.77805e-03, 1.7335e-03, -2.05936e-04, 1.14642e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964309B2/example-6")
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
