"""US10295799B2/example-15: camera lens, 4 elements, 6.37 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.37 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.5, 2.6, (1.804, 46.58)),  # 1
    (INF, 0.4, None),
    (-4.0654, 0.8, (1.6336, 23.61)),
    (6.1107, 0.5363, None),
    (INF, 0.45, None),  # 5: stop
    (35.9379, 2.1066, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (8.9245, 1.8, (1.804, 46.58)),
    (INF, 0.1846, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 5.8646, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 2.3867273e-02, -1.0770269e-01, 2.535741e-01, -2.8950542e-01, 1.6643583e-01, -3.7435977e-02),
    6: (-1.0, -9.3656196e-03, 4.6123315e-02, -9.8889895e-02, 9.2352661e-02, -4.1509573e-02, 7.4171151e-03),
    7: (-1.0, -5.4272634e-04, -4.5619504e-03, 1.4836479e-03, -1.4363318e-03, 2.8801713e-04, -1.7782189e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-15")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
