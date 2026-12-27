"""US10564405B2/embodiment-3: camera lens, 7 elements, 1.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.815, 1.0, (1.835, 42.72)),  # 1
    (6.446, 2.76, None),
    (83.0, 0.75, (1.74, 49.1)),
    (4.5, 3.68, None),
    (-6.802, 3.28, (1.818, 24.2)),  # 5
    (-8.401, 0.25, None),
    (11.188, 3.23, (1.805, 40.9)),
    (-8.05, 1.24, None),
    (INF, 1.0, None),  # 9: stop
    (6.574, 1.06, (1.773, 49.62)),  # 10
    (-4.553, 0.4, (1.923, 20.88)),
    (5.492, 0.36, None),
    (12.391, 1.17, (1.74, 49.1)),
    (-6.442, 1.89, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.700544e-03, -1.023635e-04, 1.898112e-06, -1.211579e-08),
    4: (-1.0, 3.80709e-03, 1.987742e-04, -1.463066e-05, 1.758136e-07),
    5: (0.0, -2.691462e-03, 1.159825e-04, 1.251088e-06, 0.0),
    6: (0.0, 9.469219e-04, 1.127789e-04, 3.405438e-07, 0.0),
    7: (0.0, 7.819787e-04, 7.981969e-05, -5.219877e-06, 0.0),
    8: (0.0, 3.694638e-04, 2.788199e-05, -2.070721e-06, 0.0),
    13: (0.0, -1.881749e-03, 9.691677e-04, -2.83368e-05, 0.0),
    14: (0.0, 1.230888e-03, 3.798748e-04, 7.461032e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10564405B2/embodiment-3")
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
