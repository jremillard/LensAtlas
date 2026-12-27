"""US9341825B2/example-1: wide-angle lens, 11 elements, 12.36 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.48, 3.5, (1.7725, 49.6)),  # 1
    (13.585, 8.031, None),
    (363.241, 3.0, (1.7725, 49.6)),
    (14.785, 6.14, None),
    (41.413, 3.0, (1.84666, 23.8)),  # 5
    (252.681, 18.246, None),
    (32.111, 1.0, (1.84666, 23.8)),
    (21.588, 3.0, (1.54814, 45.8)),
    (-69.778, 8.857, None),
    (INF, 1.0, None),  # 10: stop
    (12.571, 2.0, (1.48749, 70.4)),
    (-20.081, 1.0, (1.7725, 49.6)),
    (-40.683, 4.652, None),
    (-21.445, 2.4, (1.48749, 70.2)),
    (-10.823, 0.8, None),  # 15
    (-18.759, 1.697, (1.79952, 42.2)),
    (10.613, 6.5, (1.48749, 70.4)),
    (-11.579, 1.0, None),
    (-10.012, 1.5, (1.7725, 49.6)),
    (-13.233, 20.512266, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.57723e-05, -1.16818e-07, -2.55655e-10, -2.78214e-12),
    14: (0.0, -2.11457e-04, -3.16202e-07, -7.37882e-08, 2.63416e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341825B2/example-1")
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
