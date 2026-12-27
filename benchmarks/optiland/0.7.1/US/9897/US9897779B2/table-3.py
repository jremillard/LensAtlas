"""US9897779B2/table-3: miniature camera lens, 3 elements, 0.84 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.84 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.15, (1.5445, 56.98)),  # 1: stop
    (-1.23373, 0.246148, None),
    (-0.97389, 0.276354, (1.5445, 56.98)),
    (-0.50253, 0.08, None),
    (0.36652, 0.172973, (1.6425, 22.47)),  # 5
    (0.31306, 0.286431, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.332565, 7.36945e-02, 1.19965e+02, -2.80797e+03, 1.18365e+04, 6.49255e+05, -7.19958e+06),
    3: (1.070518, 1.94109e+00, 1.33024e+01, -2.6218e+02, 2.00454e+03, -4.8381e+03, 0.0),
    4: (0.18741, -2.3662e+00, 3.12577e+01, -5.39436e+01, -8.07817e+02, 4.3204e+03, 0.0),
    5: (-3.872297, 9.16459e-01, -1.63479e+01, 1.94595e+01, 2.77371e+01, -1.70967e+02, 0.0),
    6: (-1.01455, -4.01908e+00, -8.5664e-01, 2.64468e+01, -6.30522e+01, 4.95775e+01, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9897779B2/table-3")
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
