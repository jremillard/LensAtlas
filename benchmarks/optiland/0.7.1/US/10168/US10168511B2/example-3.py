"""US10168511B2/example-3: wide-angle lens, 10 elements, 2.429 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.429 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.84997, 1.014, (1.755, 52.32)),  # 1
    (3.43528, 0.908, None),
    (56.33892, 0.563, (1.53112, 55.3)),
    (4.03326, 2.704, None),
    (-10.61342, 1.014, (1.59282, 68.62)),  # 5
    (6.40959, 0.18, None),
    (7.92207, 2.254, (1.883, 40.76)),
    (-9.13862, 2.268, None),
    (INF, 0.225, None),  # 9: stop
    (7.81072, 1.046, (1.59201, 67.02)),  # 10
    (-5.87844, 0.225, None),
    (-7.77341, 0.563, (1.804, 46.58)),
    (3.52966, 2.166, (1.497, 81.54)),
    (-5.43673, 0.225, None),
    (5.5232, 2.212, (1.4971, 81.56)),  # 15
    (-3.6947, 0.225, None),
    (-5.48766, 0.563, (1.804, 46.58)),
    (5.18911, 2.383, (1.497, 81.54)),
    (-5.80642, 3.294, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -1.5616021e-17, 5.821827e-02, -1.6795855e-02, -4.4620314e-03, 2.7138794e-03, 2.1286316e-04, -2.6147784e-04, 3.9493957e-06, 1.4209536e-05, -1.7821525e-06),
    4: (-6.1427089, 1.6757237e-03, 6.5993745e-02, -1.3107042e-03, -1.4966086e-02, 2.9823671e-03, 2.7436081e-03, -1.1667856e-03, -7.8135836e-05, 1.0043735e-04, -1.3417545e-05),
    10: (0.0, 0.0, -2.7378967e-03, -8.2421224e-03, 7.6416136e-03, -3.4804569e-03, -9.6284705e-04, 2.0314291e-03, -2.0976277e-03, 1.2216191e-03, -2.9946897e-04),
    11: (0.0, 4.8800626e-17, -5.7264647e-03, -1.6312704e-04, -6.0027742e-03, 4.6198796e-03, 3.5371263e-03, -6.4904756e-03, 2.5242881e-03, 3.6751063e-05, -1.4938203e-04),
    15: (0.0, 4.7321421e-18, -3.450302e-03, 1.5410689e-03, 6.8116826e-05, -1.8641204e-03, 1.4333424e-03, -2.4307655e-04, -1.5906911e-04, 7.6879564e-05, -9.8313359e-06),
    16: (0.0, -4.7321421e-17, 4.2042678e-03, -1.5905808e-03, 4.6891768e-03, -5.10865e-03, 1.9350401e-03, 3.600294e-04, -5.3611634e-04, 1.6357494e-04, -1.7067375e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168511B2/example-3")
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
