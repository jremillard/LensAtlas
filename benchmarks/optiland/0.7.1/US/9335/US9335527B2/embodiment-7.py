"""US9335527B2/embodiment-7: camera lens, 9 elements, 4.719 mm, f/3.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.719 / 3.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.7934, 0.5081, (1.92286, 20.88)),  # 1: stop
    (13.214, 2.5369, (1.61738, 63.71)),
    (-129.7838, 0.506, None),
    (-56.4057, 0.4, (1.8061, 40.73)),
    (5.5438, 2.0524, None),  # 5
    (-310.7674, 0.6216, (1.5147, 63.78)),
    (8.2717, 0.1002, None),
    (8.2853, 1.2258, (2.1042, 17.02)),
    (14.6716, 11.564, None),
    (4.4415, 1.5114, (1.589, 61.05)),  # 10
    (-12.6054, 0.1033, None),
    (5.261, 0.9848, (1.6258, 35.74)),
    (44.6425, 0.35, (1.805, 25.45)),
    (3.1631, 4.234, None),
    (32.3776, 1.6995, (1.5312, 56.51)),  # 15
    (-12.8361, 3.781, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.236, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.45965e-05, 1.684941e-08, -3.870249e-10, 0.0),
    6: (10.0, -2.347637e-03, 1.304408e-04, -3.035511e-06, 5.383683e-08),
    7: (0.221769, -2.660925e-03, 1.544761e-04, -3.716309e-06, 5.186998e-08),
    10: (-0.602387, -3.332244e-04, -1.216785e-05, 1.203706e-05, -9.609274e-07),
    11: (-9.66609, 2.462528e-04, 1.020991e-05, 1.173059e-05, -1.365904e-06),
    15: (-10.0, 1.21087e-03, -1.416792e-04, 8.200218e-06, -1.731152e-07),
    16: (-0.565036, 1.870443e-03, -2.117025e-04, 1.120983e-05, -2.219194e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335527B2/embodiment-7")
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
