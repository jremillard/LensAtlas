"""US8630047B2/example-1: miniature camera lens, 3 elements, 2.82 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.82 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.066, 0.473, (1.525, 56)),
    (6.675, 0.403, None),
    (-1.881, 0.3, (1.6142, 26)),
    (111.996, 0.233, None),  # 5
    (1.355, 1.036, (1.525, 56)),
    (2.078, 0.3, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.509e-02, -2.582e-01, 1.002e+00, -1.583e+00, 0.0, 0.0, 0.0),
    3: (0.0, 2.379e-02, -8.082e-01, 2.826e+00, -4.581e+00, 0.0, 0.0, 0.0),
    4: (0.0, -6.315e-01, 2.666e-01, 1.399e+01, -7.833e+01, 1.823e+02, -1.657e+02, 0.0),
    5: (0.0, -1.248e+00, 3.316e+00, -2.896e+00, -4.269e+00, 1.467e+01, -1.081e+01, 0.0),
    6: (-13.26, -4.296e-01, 1.795e-01, 9.618e-02, 2.308e-02, -2.948e-01, -3.504e-02, 1.706e-01),
    7: (0.7369, -2.599e-01, 6.944e-02, -1.588e-02, -9.679e-03, 2.437e-03, 2.126e-03, -9.322e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8630047B2/example-1")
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
