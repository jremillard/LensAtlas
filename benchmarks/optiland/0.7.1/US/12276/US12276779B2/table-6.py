"""US12276779B2/table-6: wide-angle lens, 8 elements, 2.867 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.867 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.188139, 0.595676, (1.743, 49.24)),  # 1
    (2.497203, 2.087965, None),
    (29.912433, 0.507404, (1.693, 53.2)),
    (5.13646, 0.572831, None),
    (7.535142, 1.443528, (1.851, 40.1)),  # 5
    (6.145891, 0.668986, None),
    (INF, 0.137881, None),  # 7: stop
    (31.690277, 0.79915, (1.851, 40.1)),
    (-5.903793, 0.698934, None),
    (-28.701839, 1.159661, (1.623, 56.95)),  # 10
    (-4.181023, 0.199448, None),
    (9.974187, 2.244214, (1.618, 63.41)),
    (-3.164572, 0.448927, (1.74, 28.29)),
    (6.317043, 0.621246, None),
    (6.65193, 2.082304, (1.497, 81.56)),  # 15
    (-7.665571, 0.953293, None),
    (INF, 0.5, (1.517, 64.21)),
    (INF, 2.281574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.049878e-02, -1.97375e-03, 1.016378e-04, -2.980398e-06),
    4: (0.0, 1.633213e-02, -1.492121e-03, -1.203e-04, 2.163429e-05),
    15: (0.0, -6.703593e-04, 4.079467e-05, -9.749596e-07, 2.555632e-08),
    16: (0.0, 1.554856e-03, -1.073089e-06, 3.37772e-06, -1.218454e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12276779B2/table-6")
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
