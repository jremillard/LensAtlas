"""US9491348B2/example-2: camera lens, 8 elements, 52.18 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 52.18 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-43.053, 3.08, (1.58144, 40.9)),  # 1
    (37.418, 8.02, (1.72916, 54.7)),
    (-55.49, 0.4, None),
    (35.214, 1.8, (1.74077, 27.8)),
    (22.739, 5.52, (1.772501, 49.5)),  # 5
    (163.86, 3.5, None),
    (INF, 3.2, None),  # 7: stop
    (170.589, 1.0, (1.487489, 70.4)),
    (20.602, 11.44, None),
    (55.812, 4.57, (1.58313, 59.5)),  # 10
    (49.021, 0.77, None),
    (45.288, 10.0, (1.696802, 55.5)),
    (-47.014, 10.03, None),
    (-18.854, 1.2, (1.846663, 23.8)),
    (-35.051, 11.68, None),  # 15
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.08908e-06, -7.87859e-09, 4.37616e-11, -7.3833e-14),
    8: (0.0, -1.9738e-05, 9.69186e-08, -2.52021e-10, 0.0),
    9: (0.0, -2.21576e-05, 8.729e-08, -1.03567e-10, -9.12021e-13),
    10: (0.0, -5.38071e-06, -2.91411e-08, 2.33914e-10, -1.23731e-12),
    11: (0.0, -1.58052e-05, -3.81825e-08, 1.59168e-10, -9.0496e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-2")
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
