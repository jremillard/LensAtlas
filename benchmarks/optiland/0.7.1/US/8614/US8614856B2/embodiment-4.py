"""US8614856B2/embodiment-4: miniature camera lens, 4 elements, 3.523 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.523 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.328, 0.52, (1.5247, 56.2)),  # 1: stop
    (-5.555, 0.051, None),
    (-146.001, 0.302, (1.6142, 25.6)),
    (1.946, 0.616, None),
    (-2.959, 0.776, (1.5247, 56.2)),  # 5
    (-0.734, 0.044, None),
    (-36.017, 0.416, (1.5247, 56.2)),
    (0.891, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.643, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.01, -4.768e-02, 2.3709e-01, -9.5337e-01, 1.73425e+00, -1.46212e+00, 0.0, 0.0),
    2: (-0.022, 3.2481e-01, -1.65052e+00, 6.01768e+00, -1.44451e+01, 1.69735e+01, -7.7566e+00, 0.0),
    3: (14559.05, 4.1207e-01, -2.20252e+00, 9.19863e+00, -2.4517e+01, 3.41685e+01, -2.18616e+01, 4.64846e+00),
    4: (-43.793, 8.5984e-01, -2.87184e+00, 8.92026e+00, -1.75001e+01, 1.83429e+01, -7.02542e+00, -6.9484e-01),
    5: (0.393, 1.2649e-01, -9.8175e-01, 3.44768e+00, -6.82053e+00, 8.07182e+00, -5.24933e+00, 1.42362e+00),
    6: (-4.28, -2.451e-01, 1.1938e-01, 1.5507e-01, -2.9942e-01, 3.4187e-01, -2.0948e-01, 4.787e-02),
    7: (-4923.003, -2.9701e-01, 1.5811e-01, 1.7855e-01, -3.4994e-01, 2.5115e-01, -8.815e-02, 1.222e-02),
    8: (-8.204, -2.1997e-01, 1.9119e-01, -1.2942e-01, 5.907e-02, -1.802e-02, 3.305e-03, -2.834e-04),
    10: (3.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8614856B2/embodiment-4")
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
