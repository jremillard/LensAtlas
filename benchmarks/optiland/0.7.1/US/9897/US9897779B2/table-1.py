"""US9897779B2/table-1: miniature camera lens, 3 elements, 0.564 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.564 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.079548, (1.535, 56.1)),  # 1: stop
    (-1.55332, 0.1, None),
    (-0.52395, 0.244898, (1.535, 56.1)),
    (-0.42801, 0.1, None),
    (0.30738, 0.322474, (1.535, 56.1)),  # 5
    (0.39315, 0.101956, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-95.705155, 3.11858e+00, -1.62181e+01, 8.52881e+02, 3.99015e+03, 4.84899e+03, -3.10112e+03),
    3: (5.57792, 7.06073e+00, -1.13314e+02, -7.96803e+01, 8.09371e+03, 4.78545e+03, 0.0),
    4: (1.226938, -7.07465e+00, 4.92155e+01, -1.2115e+02, -2.29816e+03, -8.09035e+02, 0.0),
    5: (-2.839956, 1.03387e+00, -4.75271e+00, -2.21756e+01, 3.86713e+01, 2.11717e+01, 0.0),
    6: (-0.71367, -6.42737e-04, -3.64121e+01, -1.42529e+01, 2.42787e+01, 1.14039e+03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9897779B2/table-1")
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
