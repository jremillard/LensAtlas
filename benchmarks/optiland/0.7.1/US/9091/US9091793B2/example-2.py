"""US9091793B2/example-2: miniature camera lens, 3 elements, 2.44 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.44 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.13, 0.468, (1.5351, 56.1)),
    (-10.081, 0.347, None),
    (-1.466, 0.264, (1.6142, 26)),
    (2.827, 0.262, None),  # 5
    (0.685, 0.669, (1.5351, 56.1)),
    (1.166, 0.32, None),
    (INF, 0.2, (1.5163, 64.1)),
    (INF, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1136, -1.96e-01, 4.231e-01, -6.682e+00, 1.496e+01, -2.252e+01, 0.0, 0.0),
    3: (0.0, -8.476e-01, 3.284e+00, -3.331e+01, 1.478e+02, -3.363e+02, 2.821e+02, 0.0),
    4: (0.0, -2.665e+00, 1.405e+01, -7.699e+01, 3.044e+02, -5.98e+02, 4.344e+02, 0.0),
    5: (-107.4, -3.256e+00, 1.698e+01, -6.174e+01, 1.548e+02, -2.073e+02, 1.132e+02, 0.0),
    6: (-5.416, -6.065e-01, 6.036e-01, -4.126e-01, 1.66e-01, -8.236e-02, 6.905e-02, -2.028e-02),
    7: (-2.206, -5.149e-01, 3.978e-01, -1.06e-01, -1.347e-01, 1.338e-01, -4.72e-02, 5.59e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9091793B2/example-2")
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
