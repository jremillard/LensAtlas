"""US8416510B2/table-5: wide-angle lens, 6 elements, 1.691 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 1.691 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4, 0.9, (1.58913, 61.2)),  # 1
    (3.5, 2.0, None),
    (145.694, 0.7, (1.58913, 61.2)),
    (2.226, 1.71, None),
    (-4.641, 1.4, (1.6142, 26)),  # 5
    (-2.889, 1.15, None),
    (INF, 0.05, None),  # 7: stop
    (-7.445, 1.3, (1.497, 81.6)),
    (-2.559, 0.1, None),
    (9.565, 2.0, (1.6968, 55.5)),  # 10
    (-2.116, 0.6, (1.80518, 25.5)),
    (-7.339, 0.7, None),
    (INF, 0.7, (1.51633, 64.1)),
    (INF, 2.6282, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.219877, -1.139024e-02, -7.093122e-04, 1.037022e-03, 1.171623e-04),
    6: (-3.522369, -9.112171e-03, 4.321147e-04, 7.222161e-04, 6.192127e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8416510B2/table-5")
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
