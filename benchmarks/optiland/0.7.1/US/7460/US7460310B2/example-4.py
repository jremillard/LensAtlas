"""US7460310B2/example-4: camera lens, 7 elements, 7.85 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.85 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.707, 1.4, (1.883, 40.8)),  # 1
    (6.579, 1.89, None),
    (10.136, 1.7, (1.84666, 23.9)),
    (20.952, 17.64, None),
    (INF, -0.5, None),  # 5: stop
    (5.165, 2.47, (1.8061, 40.9)),
    (-41.754, 0.21, None),
    (-32.627, 0.61, (1.72825, 28.5)),
    (4.18, 0.6, None),
    (11.169, 0.4, (1.90136, 31.6)),  # 10
    (7.312, 1.62, (1.63854, 55.4)),
    (-22.186, 6.94, None),
    (27.721, 1.45, (1.48749, 70.2)),
    (269.441, 3.97, None),
    (INF, 1.0, (1.51633, 64.1)),  # 15
    (INF, 0.509877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.68232, -1.85834e-06, -8.50891e-08, -4.09423e-09, -5.70978e-12),
    2: (-1.04294, 2.15754e-04, 3.22993e-06, -7.72372e-08, 4.18884e-10),
    6: (-0.397654, 4.83993e-06, 2.44915e-06, -4.14938e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7460310B2/example-4")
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
