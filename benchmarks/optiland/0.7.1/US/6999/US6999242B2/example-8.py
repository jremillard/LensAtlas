"""US6999242B2/example-8: camera lens, 6 elements, 6.24 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.24 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-408.296, 1.3, (1.7725, 49.6)),  # 1
    (5.731, 1.11, None),
    (6.705, 2.0, (1.84666, 23.8)),
    (9.956, 6.61, None),
    (INF, 0.7, None),  # 5: stop
    (37.724, 1.6, (1.6968, 55.5)),
    (-11.263, 0.15, None),
    (4.068, 1.9, (1.6968, 55.5)),
    (-10.353, 0.5, (1.64769, 33.8)),
    (3.02, 4.3, None),  # 10
    (130.261, 1.8, (1.60311, 60.6)),
    (-8.133, 1.75, None),
    (INF, 2.7, (1.51633, 64.2)),
    (INF, 1.16997, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.98834, 1.10448e-03, 6.36136e-06, -1.55169e-07),
    6: (-110.342, -1.46479e-04, 2.09594e-05, -3.06969e-06),
    8: (-0.330676, 4.58158e-04, 3.2558e-06, 2.67999e-06),
    11: (0.0, -9.13704e-04, 2.07821e-05, -7.46835e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6999242B2/example-8")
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
