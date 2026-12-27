"""US8670192B2/example-10: miniature camera lens, 5 elements, 4.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-22.3614, 1.196, (1.58913, 61.1)),  # 1
    (3.2384, 2.1398, None),
    (7.6293, 3.4858, (1.804, 46.6)),
    (-6.5984, 0.9013, None),
    (INF, 1.8113, None),  # 5: stop
    (-3.052, 0.7, (1.61396, 25.5)),
    (6.9639, 0.15, None),
    (4.6065, 1.7582, (1.53389, 56)),
    (-5.3413, 0.2, None),
    (5.8964, 1.682, (1.53389, 56)),  # 10
    (-16.6937, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.7139, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    5: (10.0, 0.0, 2.2235938e-03, 1.2193945e-04, -1.1982907e-04, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 2.0722181e-03, -1.2362155e-03, -6.1834968e-04, -7.8133295e-05, 4.6035219e-05, 3.285482e-05, -3.1171885e-05, -3.649551e-06),
    7: (-1.0, -1.7812604e-03, -1.6535624e-03, -3.3775493e-04, 1.3913228e-04, 4.9807935e-05, -2.2114935e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -4.5711547e-04, 3.5222935e-03, 5.2499046e-05, -3.4015944e-05, -1.5481925e-05, -1.9392023e-06, -1.5712458e-05, 5.3320077e-06),
    9: (-6.247, -2.6909203e-03, -4.1504499e-04, -1.9663766e-06, 3.0684511e-04, 6.5483691e-05, 2.4460013e-05, 0.0, 0.0),
    10: (-1.0, -2.4699929e-03, -1.9346358e-04, -3.8738403e-05, 0.0, 3.0838719e-05, 4.5327337e-05, 0.0, 0.0),
    11: (0.0, 0.0, 0.0, 0.0, 0.0, 2.5384594e-05, 7.6931898e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-10")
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
