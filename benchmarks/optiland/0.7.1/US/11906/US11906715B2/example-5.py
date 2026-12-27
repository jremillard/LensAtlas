"""US11906715B2/example-5: camera lens, 13 elements, 30.923 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 30.923 / 3.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (81.41749, 1.05, (1.81, 41)),  # 1
    (16.87348, 7.97, None),
    (-83.49248, 1.5, (1.497, 81.59)),
    (33.70011, 2.445, None),
    (66.56054, 3.0, (1.80811, 22.69)),  # 5
    (315.43341, 7.68, None),
    (45.10867, 5.225, (1.6968, 55.53)),
    (-71.4295, 6.11, None),
    (28.19202, 1.0, (1.80166, 44.28)),
    (13.80947, 6.711, (1.6633, 59.52)),  # 10
    (303.42858, 6.511, None),
    (INF, 5.0, None),  # 12: stop
    (46.29398, 1.5, (1.9007, 37.05)),
    (10.99195, 5.01, (1.56907, 71.31)),
    (199.2424, 4.851, None),  # 15
    (-100.5058, 5.0, (1.58913, 61.15)),
    (-19.42692, 1.241, None),
    (-198.74315, 5.417, (2.00272, 19.32)),
    (-29.74449, 1.01, (1.738, 32.33)),
    (55.43413, 3.631, None),  # 20
    (-89.84468, 0.8, (1.95906, 17.47)),
    (491.19263, 3.002, None),
    (70.08481, 3.709, (1.73909, 54.09)),
    (-471043.65325, 22.826, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 0.009, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.2281122e-07, -8.0918552e-07, 3.0894208e-08, -1.4949584e-10, 3.0853454e-11, -8.0744135e-13, -3.6267415e-14, -5.328293e-15, -2.4053076e-16, -2.0985747e-17, 2.6891746e-18, 8.5950377e-20, 8.9705856e-21, -5.1171638e-22, -4.891772e-23, 1.638855e-24, 1.4937497e-26),
    2: (0.0, -1.0786505e-05, -1.0264242e-06, -1.2603954e-08, 7.285053e-10, -1.9552704e-10, 1.5982032e-12, 1.6462503e-13, -9.2532245e-14, 1.0128245e-14, -9.8589728e-16, 3.6516714e-17, 2.7693033e-18, -9.0005895e-19, 7.4637371e-20, -2.4287075e-22, -1.6686214e-22, 3.6961748e-24),
    16: (0.0, -3.7208403e-05, 2.4918853e-06, 8.2587863e-08, -9.7105562e-08, 1.8355715e-09, 1.5177218e-09, 2.6265178e-11, -1.5302546e-11, -8.1345029e-13, 9.2009885e-14, 2.7738118e-15, 2.8556468e-16, -1.8855929e-16, 3.091663e-17, 4.4502685e-20, -2.8980417e-19, 1.358704e-20),
    17: (0.0, -1.9193642e-05, 2.9830437e-06, -2.4788105e-07, -5.0818631e-08, 4.9197427e-09, 1.3996079e-10, -6.6449624e-12, -6.7712184e-13, -6.1036418e-14, -2.8389102e-14, 1.2053373e-15, 1.9296208e-16, 3.4420524e-17, -3.0564156e-18, -5.2642755e-19, 5.9877719e-20, -1.4280268e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906715B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
