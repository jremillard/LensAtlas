"""US9952413B2/example-1: wide-angle lens, 7 elements, 2.44 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.44 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.1172, 1.5, (1.62299, 58.16)),  # 1
    (6.3609, 1.5657, None),
    (5.1945, 1.0, (1.61921, 63.85)),
    (1.7988, 2.5, None),
    (7.7408, 2.0, (1.7552, 27.53)),  # 5
    (-77.3187, 2.0, None),
    (INF, 0.2, None),  # 7: stop
    (-6.622, 1.233, (2.00178, 19.32)),
    (-11.4178, 0.2, None),
    (12.1554, 2.1247, (1.59522, 67.73)),  # 10
    (-4.0777, 0.5968, None),
    (10.8866, 2.5, (1.61881, 63.85)),
    (-3.8432, 0.2043, None),
    (-4.0022, 1.0218, (1.92286, 20.88)),
    (-10.0786, 3.0222, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-4.7124836, -6.9797215e-04, -2.4087837e-04, -1.6239874e-05, 4.6097718e-06, 1.0927984e-06, -4.5383429e-09, -2.5471728e-08, 1.1012681e-09),
    4: (-1.027421136, -1.2901199e-03, -3.2590284e-05, -1.0236271e-05, -8.5665289e-06, -1.858639e-06, -1.0279228e-07, -2.4824479e-08, -3.7808581e-09),
    8: (8.9999932, 1.3983993e-04, -3.0656526e-05, -8.6517785e-05, 1.9623428e-04, 6.8792185e-05, -4.3283078e-05, 3.3125837e-05, 1.1038598e-04),
    9: (2.6827054, 2.7383483e-05, 2.0317561e-04, 1.3739705e-04, 7.2046052e-05, 1.9987841e-05, 2.9432303e-05, 1.0864921e-05, 4.4723238e-06),
    12: (-7.9723772, -7.6351514e-05, -8.5450142e-05, 1.5255919e-05, 1.0415505e-05, 2.813933e-06, 7.7898782e-07, 1.7539824e-07, 7.1702753e-08),
    13: (-1.7346783, 9.94296e-05, 5.2344454e-04, 1.3429253e-04, -1.5205173e-05, -7.9511004e-06, -1.1787152e-07, 1.8046883e-07, 1.0812656e-08),
    14: (-0.67553365, 1.63262e-03, 1.5506045e-04, 5.9771037e-05, 1.3974466e-05, 3.9283222e-06, -5.3846826e-07, -1.5374489e-07, -8.7888705e-08),
    15: (5.2989161, 2.0581332e-03, 6.6793276e-04, 8.990819e-05, -6.76054e-06, -7.9899035e-06, 4.4767828e-06, 1.0349923e-06, 7.4565929e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952413B2/example-1")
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
