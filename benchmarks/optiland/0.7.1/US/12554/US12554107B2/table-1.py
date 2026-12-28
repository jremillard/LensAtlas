"""US12554107B2/table-1: wide-angle lens, 7 elements, 2.87 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.87 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.846, 1.0, (1.804, 46.57)),  # 1
    (4.601, 4.356, None),
    (-12.548, 0.617, (1.488, 70.42)),
    (4.337, 1.543, None),
    (21.284, 1.634, (1.805, 25.48)),  # 5
    (-21.284, 1.534, None),
    (21.877, 4.106, (1.729, 54.67)),
    (-7.313, 0.071, None),
    (INF, 0.083, None),  # 9: stop
    (7.686, 2.887, (1.593, 68.53)),  # 10
    (-4.574, 0.697, (1.762, 26.61)),
    (7.218, 1.808, None),
    (7.483, 3.468, (1.554, 71.72)),
    (-7.516, 2.3, None),
    (INF, 0.4, (1.517, 64.21)),  # 15
    (INF, 0.945, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.595, 9.017e-05, 4.796e-05, -3.474e-06, 1.942e-07, -3.486e-09),
    14: (-2.602, 3.606e-04, -1.788e-05, 4.611e-06, -2.012e-07, 4.248e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554107B2/table-1")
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
