"""US9939610B2/embodiment-2: miniature camera lens, 5 elements, 0.901 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.901 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.6524, 0.6, (1.7725, 49.6)),  # 1
    (3.3646, 2.4238, None),
    (-38.5061, 0.6, (1.5336, 56.2)),
    (1.3082, 1.2662, None),
    (7.9711, 1.4044, (1.82115, 24.1)),  # 5
    (-5.2988, 1.6153, None),
    (INF, 0.0563, None),  # 7: stop
    (2.251, 0.5, (1.6345, 23.9)),
    (0.9928, 2.1033, (1.5336, 56.2)),
    (-1.8309, 1.3452, None),  # 10
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-109.248, -9.57053e-04, -6.69898e-04, 1.6932e-04, -1.63976e-05, 3.68253e-07, 0.0, 0.0),
    4: (-0.663502, -2.53233e-02, -2.5191e-03, 8.84882e-04, -3.87419e-04, 3.4907e-06, 0.0, 0.0),
    5: (1.7458, 4.60358e-05, 8.96602e-05, -9.23349e-05, -2.74031e-06, -3.42497e-06, 0.0, 0.0),
    6: (-2.5259, 1.57165e-03, -3.2828e-04, -1.65913e-04, -7.25004e-06, 5.19458e-06, 0.0, 0.0),
    8: (0.572001, 1.08381e-02, -3.16155e-02, 8.46368e-03, 1.18491e-02, -6.31041e-05, 0.0, 0.0),
    9: (-0.208296, 2.44004e-01, -8.31894e-01, 1.68507e+00, -2.26001e+00, 1.19147e+00, 3.44757e-01, -4.38893e-01),
    10: (-1.57275, 2.38155e-02, -1.10219e-03, 4.56091e-03, -6.2458e-04, 4.65049e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-2")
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
