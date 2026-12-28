"""US6999242B2/example-14: camera lens, 7 elements, 1 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.701, 0.21, (1.8061, 40.7)),  # 1
    (0.876, 0.28, None),
    (1.641, 0.31, (1.84666, 23.9)),
    (7.676, 2.58, None),
    (INF, 0.11, None),  # 5: stop
    (0.797, 0.37, (1.7433, 49.3)),
    (38.519, 0.08, (1.647689, 33.8)),
    (0.674, 0.09, None),
    (2.419, 0.07, (1.84666, 23.9)),
    (1.359, 0.25, (1.603112, 60.6)),  # 10
    (-2.632, 0.72, None),
    (3.108, 0.24, (1.58913, 61.3)),
    (-25.016, 0.42, None),
    (INF, 0.43, (1.51633, 64.1)),
    (INF, 0.443921, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.25821, 2.69487e-01, -1.72442e-01, 1.53228e-01, -1.20333e-01, 4.19943e-02),
    6: (-0.0988795, -7.77363e-02, -4.83226e-02, -1.6917e-01, 7.89854e-03, 0.0),
    12: (-2.86549, -2.1954e-02, 1.90603e-01, -6.03124e-01, 7.172e-01, -5.2966e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6999242B2/example-14")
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
