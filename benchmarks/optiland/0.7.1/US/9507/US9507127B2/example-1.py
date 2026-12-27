"""US9507127B2/example-1: camera lens, 7 elements, 4.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.5983, 0.9, (1.755, 52.3)),  # 1
    (3.9407, 2.2, None),
    (1418.189, 2.7, (1.6889, 31.1)),
    (-8.6283, 0.2674, None),
    (35.517, 3.45, (1.618, 63.3)),  # 5
    (-6.5413, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-7.7661, 0.8527, (1.8081, 22.8)),
    (13.1836, 0.6, None),
    (-128.298, 3.0, (1.6935, 53.2)),  # 10
    (-6.2299, 0.1072, None),
    (7.9583, 3.5, (1.618, 63.3)),
    (-7.2032, 0.9972, None),
    (-5.3495, 0.8502, (1.6989, 30.1)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.74583, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 9.4054568e-04, -9.6514452e-04, 2.8120323e-04, -4.8998712e-04, 1.1874261e-04, 9.9267336e-05, -5.170625e-05, 6.6665663e-06, 0.0),
    10: (0.0, 7.995913e-04, -8.3031227e-04, 3.7856728e-05, -5.9007147e-04, 5.4237086e-04, -1.986196e-04, 1.3536992e-05, 4.2587338e-06, -4.5704597e-07),
    11: (0.0, 5.3789577e-03, -8.8065545e-03, 5.8275261e-03, -8.9014027e-04, -7.0952284e-04, 2.2388477e-04, 6.3404446e-05, -3.6597826e-05, 4.4253374e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-1")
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
