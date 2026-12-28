"""US12704698B2/embodiment-1: wide-angle lens, 5 elements, 4 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 4 / 1.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.248, 1.297, (1.545, 56.003)),  # 1
    (2.471, 3.755, None),
    (-300.0, 2.961, (1.64, 23.529)),
    (-9.674, 0.695, None),
    (INF, 0.063, None),  # 5: stop
    (10.309, 2.935, (1.545, 56.003)),
    (-7.855, 0.849, None),
    (-14.219, 1.801, (1.661, 20.373)),
    (5.61, 0.119, None),
    (6.701, 4.332, (1.729, 54.041)),  # 10
    (-6.873, 1.0, None),
    (INF, 0.4, (1.517, 64.167)),
    (INF, 4.737, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.0266e-03, 1.783e-05, -1.8691e-07, 8.0147e-10, -1.7266e-13),
    2: (-0.60885, 2.092e-04, -2.4521e-05, -4.1889e-06, -3.7876e-08, 7.9668e-09),
    3: (0.0, 3.9984e-04, 4.5908e-05, -6.5752e-06, 6.5072e-07, 4.2775e-09),
    4: (0.0, 2.1563e-03, -1.396e-04, 4.8768e-06, 5.6426e-07, 5.8054e-09),
    6: (0.0, 2.9131e-03, -2.4005e-04, 1.8024e-05, -7.871e-07, 3.0279e-10),
    7: (0.0, -1.4172e-03, -8.0451e-05, 1.296e-05, -6.6557e-07, 9.0201e-10),
    8: (0.0, -5.1725e-03, -7.2652e-05, 3.5759e-06, 5.7384e-08, 2.3549e-09),
    9: (0.0, -3.8068e-03, 8.6679e-05, -1.9849e-06, 1.0863e-08, 2.1047e-10),
    10: (0.0, -1.6058e-03, 1.7445e-05, 3.0821e-07, -1.0736e-08, 2.5915e-11),
    11: (0.0, 6.3988e-04, 2.1635e-06, 1.3236e-06, -1.354e-08, -4.9893e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12704698B2/embodiment-1")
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
