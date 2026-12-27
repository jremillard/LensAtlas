"""US10168511B2/example-4: wide-angle lens, 10 elements, 2.427 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.427 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.28675, 1.014, (1.76195, 39.75)),  # 1
    (3.44528, 0.918, None),
    (54.28958, 0.572, (1.53112, 55.3)),
    (3.96842, 2.704, None),
    (-11.17232, 0.769, (1.59282, 68.62)),  # 5
    (5.92758, 0.249, None),
    (6.97163, 2.254, (1.883, 40.76)),
    (-8.67334, 2.197, None),
    (INF, 0.225, None),  # 9: stop
    (9.9267, 0.946, (1.53112, 55.3)),  # 10
    (-5.51831, 0.225, None),
    (-8.44517, 0.563, (1.804, 44.67)),
    (3.67668, 2.223, (1.497, 81.54)),
    (-4.69168, 0.225, None),
    (5.72821, 2.245, (1.4971, 81.56)),  # 15
    (-3.59461, 0.225, None),
    (-4.99682, 0.563, (1.80401, 39.38)),
    (5.51616, 2.342, (1.497, 81.54)),
    (-5.70469, 3.168, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 0.0, 6.3467644e-02, -2.0302048e-02, -4.2245429e-03, 3.2379128e-03, 9.3237854e-05, -2.972395e-04, 1.4526182e-05, 1.5084924e-05, -2.1126336e-06),
    4: (-5.6625881, 9.4599599e-04, 7.2544919e-02, -4.7679014e-03, -1.582928e-02, 4.1591869e-03, 2.6739984e-03, -1.3091898e-03, -6.7733436e-05, 1.0583795e-04, -1.3417545e-05),
    10: (0.0, 2.838163e-17, -6.5255337e-03, -6.7018768e-03, 5.1131605e-03, -3.3306746e-03, 1.1372324e-04, 1.2691234e-03, -2.0661428e-03, 1.3617306e-03, -3.5929859e-04),
    11: (0.0, -4.9329153e-18, -8.4876305e-03, -6.0603967e-04, -5.1252984e-03, 3.7550491e-03, 3.3136359e-03, -6.3055258e-03, 2.5966521e-03, 2.0990285e-05, -1.6940103e-04),
    15: (0.0, 0.0, -3.349869e-03, 1.2689144e-03, 2.8108365e-04, -1.8787243e-03, 1.3870363e-03, -2.2999017e-04, -1.5661979e-04, 7.5874038e-05, -9.7189159e-06),
    16: (0.0, -1.8928568e-17, 3.7995285e-03, -1.7222049e-03, 4.9645791e-03, -5.2028907e-03, 1.896419e-03, 3.8859329e-04, -5.3692051e-04, 1.6158069e-04, -1.668311e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168511B2/example-4")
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
