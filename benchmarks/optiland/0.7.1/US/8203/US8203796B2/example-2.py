"""US8203796B2/example-2: miniature camera lens, 5 elements, 4.28 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.28 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.562, 0.62, (1.54454, 55.93)),
    (-5.723, 0.04, None),
    (5.33, 0.33, (1.63494, 23.91)),
    (1.462, 0.29, None),  # 5
    (-41.633, 0.34, (1.60352, 28.21)),
    (-6.459, 0.51, None),
    (-2.971, 0.33, (1.60352, 28.21)),
    (-1.697, 0.58, None),
    (-1.453, 0.81, (1.54454, 55.93)),  # 10
    (-7.483, 0.25, None),
    (INF, 0.2, (1.51633, 64.14)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.251, -6.57688e-03, -1.08256e-02, -2.88799e-02, -5.91158e-03),
    3: (5.554, 6.34805e-02, -1.12391e-01, 1.01639e-01, -5.33485e-02),
    4: (-171.109, 5.52591e-02, -5.59237e-02, 1.30568e-01, -5.13041e-02),
    5: (-0.238, -1.73099e-01, 2.88831e-01, -2.17465e-01, 1.23197e-01),
    6: (43.598, -8.87746e-02, -7.59662e-02, 2.87338e-01, -1.19189e-01),
    7: (25.501, -5.60907e-02, -6.79959e-02, 1.24828e-01, 3.11344e-02),
    8: (0.363, -4.35137e-02, -4.64459e-02, -8.27315e-03, 1.12264e-03),
    9: (0.173, 6.74807e-02, 1.99499e-02, -6.40927e-03, 1.56685e-03),
    10: (-1.578, 5.99798e-02, -8.31077e-03, 7.03202e-04, -5.05168e-05),
    11: (-200.0, -2.41208e-02, -7.90557e-04, -3.92103e-04, 4.61755e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8203796B2/example-2")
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
