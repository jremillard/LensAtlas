"""US12276779B2/table-2: wide-angle lens, 8 elements, 2.868 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.868 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.819722, 0.602392, (1.901, 37.05)),  # 1
    (2.854768, 2.138819, None),
    (-5.726532, 1.070475, (1.693, 53.2)),
    (363.784943, 1.14669, None),
    (-12.38521, 0.910028, (2.001, 25.44)),  # 5
    (-4.731318, 0.152955, None),
    (INF, 0.569157, None),  # 7: stop
    (-5.067608, 1.030129, (1.456, 90.27)),
    (-3.008328, 0.458779, None),
    (7.910199, 1.489988, (1.593, 68.53)),  # 10
    (-6.313031, 0.231864, None),
    (-11.756423, 0.44996, (1.762, 26.61)),
    (2.950239, 1.924232, (1.593, 68.53)),
    (26.757152, 0.684653, None),
    (8.172556, 1.639889, (1.497, 81.52)),  # 15
    (-20.0, 0.953293, None),
    (INF, 0.5, (1.517, 64.21)),
    (INF, 2.046704, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-4.217173, 1.706092e-02, -1.780814e-03, 1.102268e-04, -3.870196e-06, 0.0),
    4: (49.999997, 2.889048e-02, 2.977625e-04, 1.560866e-04, 3.308395e-05, 0.0),
    10: (5.665537, 6.620032e-05, 2.293509e-04, -5.538413e-05, 9.671675e-06, -6.115581e-07),
    11: (-2.123293, 1.972482e-03, 3.127328e-04, -5.462441e-05, 1.138465e-05, -5.986376e-07),
    15: (3.029134, -7.157074e-04, 2.398514e-05, -4.390625e-06, -5.317827e-07, 1.658888e-08),
    16: (4.095426, 7.276872e-04, 1.101406e-05, 1.165218e-05, -1.917691e-06, 5.258389e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12276779B2/table-2")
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
