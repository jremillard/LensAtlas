"""US8861095B2/example-2: miniature camera lens, 6 elements, 4.61 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.61 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.713, 0.761, (1.535, 56.1)),  # 1
    (70.172, 0.058, None),  # 2: stop
    (7.625, 0.309, (1.6355, 24)),
    (2.638, 0.723, None),
    (8.695, 0.317, (1.6355, 24)),  # 5
    (6.886, 0.189, None),
    (-14.611, 0.498, (1.535, 56.1)),
    (-20.256, 0.052, None),
    (-6.014, 0.348, (1.535, 56.1)),
    (-5.126, 0.141, None),  # 10
    (1.836, 0.901, (1.535, 56.1)),
    (1.469, 0.25, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.737e-03, -2.527e-02, 5.628e-02, -6.839e-02, 4.299e-02, -1.158e-02, 0.0),
    2: (0.0, -1.023e-01, 2.115e-01, -2.394e-01, 1.602e-01, -6.154e-02, 9.655e-03, 0.0),
    3: (0.0, -1.635e-01, 2.984e-01, -3.331e-01, 2.42e-01, -1.058e-01, 2.218e-02, 0.0),
    4: (0.0, -7.844e-02, 1.435e-01, -1.608e-01, 1.551e-01, -9.688e-02, 3.168e-02, 0.0),
    5: (0.0, -9.312e-02, -1.363e-02, 5.838e-02, -2.007e-01, 1.697e-01, -4.926e-02, 0.0),
    6: (0.0, -1.823e-01, 1.779e-01, -1.456e-01, 4.276e-02, 0.0, 0.0, 0.0),
    7: (0.0, -4.409e-01, 5.705e-01, -3.472e-01, 1.071e-01, -1.299e-02, 0.0, 0.0),
    8: (0.0, -4.68e-01, 6.624e-01, -6.818e-01, 4.797e-01, -2.026e-01, 4.589e-02, -4.276e-03),
    9: (0.0, 3.261e-01, -2.92e-01, 1.097e-01, -1.424e-02, -4.195e-03, 1.887e-03, -2.101e-04),
    10: (0.0, 3.433e-01, -2.584e-01, 8.531e-02, -6.981e-03, -4.528e-03, 1.434e-03, -1.26e-04),
    11: (-0.8377, -2.882e-01, 1.513e-01, -4.549e-02, 5.229e-03, 1.543e-04, -2.335e-05, -4.869e-06),
    12: (-6.143, -6.398e-02, 9.073e-03, 4.646e-03, -3.459e-03, 9.031e-04, -1.084e-04, 5.005e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861095B2/example-2")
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
