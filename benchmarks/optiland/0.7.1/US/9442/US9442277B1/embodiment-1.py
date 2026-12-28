"""US9442277B1/embodiment-1: wide-angle lens, 7 elements, 2.708 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.708 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.451, 0.725, (1.806, 40.9)),  # 1
    (4.696, 1.916, None),
    (7.285, 0.978, (1.809, 40.4)),
    (2.238, 1.66, None),
    (16.605, 5.619, (1.834, 37.2)),  # 5
    (-7.274, 1.792, None),
    (INF, -0.06, None),  # 7: stop
    (5.882, 1.885, (1.639, 55.4)),
    (-7.396, 0.925, None),
    (-5.493, 0.7, (1.762, 26.5)),  # 10
    (3.585, 2.231, (1.497, 81.5)),
    (-9.915, 0.15, None),
    (6.075, 2.306, (1.495, 81)),
    (-14.117, 0.502, None),
    (INF, 0.5, (1.517, 64.2)),  # 15
    (INF, 2.173, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -3.5631e-03, 2.8145e-05, 5.8945e-07, 0.0, 0.0, 0.0),
    4: (-0.8015, -2.1755e-03, -1.8533e-04, 6.6918e-06, 0.0, 0.0, 0.0),
    13: (-1.7398, 2.7408e-04, -5.5668e-05, -6.6867e-07, -1.1378e-07, -2.7097e-09, 4.8407e-10),
    14: (0.0, 2.9458e-03, -1.2089e-04, -6.1697e-06, 5.3667e-08, 1.5205e-09, 1.8162e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9442277B1/embodiment-1")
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
