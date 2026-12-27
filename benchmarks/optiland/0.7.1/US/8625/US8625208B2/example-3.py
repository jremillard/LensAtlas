"""US8625208B2/example-3: miniature camera lens, 5 elements, 4.37 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (1.582, 0.71, (1.53368, 55.9)),
    (-14.734, 0.03, None),
    (9.403, 0.34, (1.6142, 25.59)),
    (1.809, 0.55, None),  # 5
    (-35.816, 0.55, (1.54455, 55.96)),
    (-5.163, 0.28, None),
    (-3.994, 0.58, (1.54455, 55.96)),
    (-1.168, 0.49, None),
    (-1.0, 0.34, (1.53368, 55.9)),  # 10
    (-9.685, 0.31, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.253, 7.90191e-03, -1.2456e-02, 3.07739e-02, 0.0, 0.0, 0.0),
    3: (-571.08, 6.24043e-02, -4.81337e-02, 7.566e-02, 0.0, 0.0, 0.0),
    4: (-191.722, 2.11486e-02, -8.74044e-02, 9.5313e-02, -4.43688e-02, 0.0, 0.0),
    5: (1.395, -7.94063e-02, 4.11414e-02, -5.08455e-02, 2.81381e-02, 0.0, 0.0),
    6: (0.0, -1.93547e-02, -2.80371e-02, 4.12299e-02, -8.41747e-03, 0.0, 0.0),
    7: (-3.638, 1.21548e-02, -5.72345e-02, -1.54447e-02, 1.81783e-02, 0.0, 0.0),
    8: (1.119, -5.92396e-02, 9.68108e-02, -1.06343e-01, 3.51129e-02, -2.24308e-03, 0.0),
    9: (-0.577, 1.81164e-02, 7.11401e-02, -1.79679e-02, 2.28202e-03, 8.1281e-05, 0.0),
    10: (-1.706, 4.73943e-02, -8.21518e-03, 8.52622e-04, 1.30597e-04, -1.79516e-05, -3.82657e-06),
    11: (-585.788, -2.20897e-02, 2.54385e-03, -8.2371e-04, 3.3588e-05, 1.05741e-05, -1.46047e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8625208B2/example-3")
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
