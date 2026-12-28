"""US9753256B2/example-9: camera lens, 6 elements, 10.13 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.13 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.5, 1.3, (1.5891, 61.1)),  # 1
    (5.5925, 1.72764, None),
    (9.7899, 2.5, (1.5176, 63.5)),
    (-16.8921, 0.2, None),
    (6.3624, 2.65, (1.883, 40.8)),  # 5
    (15.1443, 0.66785, None),
    (INF, 0.30067, None),  # 7: stop
    (-61.9457, 0.70003, (1.9229, 18.9)),
    (5.1062, 0.96162, None),
    (-12.815, 2.45384, (1.8348, 42.7)),  # 10
    (-7.1081, 0.2, None),
    (7.969, 2.30002, (1.618, 63.3)),
    (-143.2444, 5.43417, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-0.2782116, -1.36693e-03, 1.3835279e-03, -9.0882039e-04, 1.6359548e-04, 1.9568894e-04, -1.5386793e-04, 4.1918986e-05, -4.1408207e-06),
    4: (-3.129809, -9.9218022e-04, 7.3431062e-04, -7.3135958e-04, 1.7691122e-04, 5.702785e-06, -2.2950808e-05, 7.1230757e-06, -8.3258305e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-9")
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
