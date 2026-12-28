"""US11829005B2/embodiment-1: wide-angle lens, 8 elements, 2.757 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.757 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.698062, 0.6, (1.713, 53.87)),  # 1
    (3.149247, 1.805832, None),
    (4.729328, 0.5, (1.808, 40.92)),
    (2.12346, 1.511239, None),
    (29.4562, 1.39503, (1.911, 35.26)),  # 5
    (-4.267443, 0.5, (1.607, 56.66)),
    (-14.060062, 0.8, None),
    (INF, 0.6, None),  # 8: stop
    (9.095274, 1.311782, (1.774, 49.6)),
    (-8.748841, 0.1, None),  # 10
    (17.619924, 1.758061, (1.593, 68.53)),
    (-3.03321, 0.5, (1.785, 25.72)),
    (13.527142, 0.989673, None),
    (4.848865, 2.128383, (1.497, 81.52)),
    (-13.188461, 0.3, None),  # 15
    (INF, 0.5, (1.517, 64.2)),
    (INF, 2.699818, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.461678, -1.973816e-03, -1.092328e-03, 1.300557e-04, -5.286833e-06, 2.903912e-20),
    4: (-0.76878, 3.904268e-03, -2.233602e-03, 2.748518e-04, -1.757353e-05, 3.147059e-22),
    9: (6.197226, 4.309783e-03, 7.059398e-04, 1.057363e-04, -8.207393e-06, -3.81563e-22),
    10: (-47.876973, -5.137853e-03, 3.275222e-03, -4.620961e-04, 9.393574e-05, -1.182229e-21),
    14: (-0.73631, -2.797389e-03, 1.474756e-04, -7.219679e-06, -1.748435e-07, 5.586896e-20),
    15: (1.668835, 2.458659e-03, -6.260831e-05, -1.485496e-06, -2.451171e-07, 2.566115e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11829005B2/embodiment-1")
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
