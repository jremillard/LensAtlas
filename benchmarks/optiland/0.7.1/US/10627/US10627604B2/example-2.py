"""US10627604B2/example-2: wide-angle lens, 5 elements, 2.63 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.63 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.912, 0.4, (1.5348, 55.7)),  # 1
    (3.367, 0.828, None),
    (2.947, 0.4, (1.5348, 55.7)),
    (2.661, 2.063, None),
    (-4.263, 4.329, (1.5348, 55.7)),  # 5
    (-3.041, 0.341, None),
    (INF, 1.289, None),  # 7: stop
    (4.528, 1.722, (1.5348, 55.7)),
    (-1.948, 0.146, None),
    (-2.264, 0.522, (1.6503, 21.5)),  # 10
    (-22.495, 0.577, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.089, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.455, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.06341, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.5593, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.1015, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.044e-03, -4.103e-04, 7.368e-05, -1.695e-06, 0.0, 0.0, 0.0),
    6: (0.3536, 1.426e-02, 1.931e-03, -9.88e-04, 1.948e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.633e-02, 5.821e-03, -6.248e-03, 1.955e-03, -1.564e-04, -6.389e-05, 1.09e-05),
    9: (-6.852, -7.967e-02, 6.423e-02, -3.384e-02, 1.074e-02, -1.899e-03, 1.483e-04, -1.704e-06),
    10: (0.0, -2.625e-02, 4.034e-02, -1.036e-02, -8.553e-04, 1.482e-03, -3.761e-04, 3.275e-05),
    11: (0.0, -3.107e-02, 3.139e-02, -7.919e-03, 1.084e-03, 2.345e-05, 3.723e-05, -1.195e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10627604B2/example-2")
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
