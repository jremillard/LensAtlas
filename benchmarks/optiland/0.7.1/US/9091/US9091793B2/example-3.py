"""US9091793B2/example-3: miniature camera lens, 3 elements, 2.62 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.62 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.091, 0.472, (1.5351, 56.1)),
    (10.865, 0.421, None),
    (-1.217, 0.28, (1.5837, 30.1)),
    (10.0, 0.242, None),  # 5
    (0.821, 0.743, (1.5351, 56.1)),
    (1.777, 0.2, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.9, 4.158e-01, -4.115e-01, -1.068e+00, 3.734e+00, -5.274e+00, 0.0, 0.0),
    3: (0.02677, -2.415e-01, -3.388e-01, 7.147e-01, -2.887e+00, -2.448e+00, 0.0, 0.0),
    4: (-8.493, -1.418e+00, -8.091e-02, 3.469e+01, -1.962e+02, 4.734e+02, -4.435e+02, 0.0),
    5: (-300.0, -2.073e+00, 7.373e+00, -1.509e+01, 2.079e+01, -1.333e+01, 1.611e+00, 0.0),
    6: (-6.31, -5.243e-01, 6.774e-01, -5.148e-01, 1.492e-01, -1.744e-03, 0.0, 0.0),
    7: (0.3344, -3.967e-01, 1.381e-01, -7.118e-03, -2.04e-02, -1.287e-02, 1.41e-02, -3.796e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9091793B2/example-3")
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
