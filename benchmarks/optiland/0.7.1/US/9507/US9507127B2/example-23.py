"""US9507127B2/example-23: camera lens, 7 elements, 4.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.9741, 0.9, (1.7725, 49.6)),  # 1
    (4.5328, 2.2, None),
    (68.7766, 2.8999, (1.9037, 31.3)),
    (-14.8812, 0.2497, None),
    (22.8806, 2.0, (1.5316, 55.5)),  # 5
    (-9.6486, 0.2, None),
    (INF, 0.7498, None),  # 7: stop
    (-7.1168, 1.0001, (1.6335, 23.6)),
    (16.1226, 0.6, None),
    (80.6488, 3.0, (1.5316, 55.5)),  # 10
    (-5.8923, 0.1072, None),
    (5.8806, 3.75, (1.618, 63.3)),
    (-8.8513, 0.9025, None),
    (-4.9121, 0.8502, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.3499, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0, 1.3421626e-04, -8.0860083e-04, 1.3499613e-03, -2.7415173e-04, 1.2332607e-06, 7.3377169e-06, 0.0, 0.0, 0.0),
    6: (0.0, 3.3134245e-03, 4.6827087e-03, 6.5996414e-04, -2.7402194e-04, 5.7525391e-05, -2.1410289e-05, 0.0, 0.0, 0.0),
    8: (0.0, 1.0800831e-02, 1.0393327e-02, -2.6599076e-03, 1.2000222e-04, -8.9992234e-05, -1.5226181e-05, 1.9045593e-06, 0.0, 0.0),
    9: (0.0, 2.0123379e-02, -5.1529673e-03, 3.4352523e-03, -4.2668625e-04, -2.4318213e-05, -1.0019977e-05, 0.0, 0.0, 0.0),
    10: (0.0, 5.1623525e-03, 1.6503112e-03, -4.077861e-03, 1.484318e-03, 1.0208083e-03, -4.5662131e-04, -7.6888809e-05, 6.3289655e-05, -8.4938625e-06),
    11: (0.0, -5.1947139e-03, 4.2061642e-03, -2.0339947e-03, 6.7475444e-04, -4.6555276e-04, 1.4330343e-04, 4.7558816e-05, -3.433226e-05, 4.995413e-06),
    14: (-3.1798927, -2.2058279e-03, -2.6804717e-03, -1.3195433e-03, 3.5054433e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-23")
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
