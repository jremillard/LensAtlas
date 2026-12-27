"""US12724242B2/table-17: camera lens, 8 elements, 10.324 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.324 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -9.752, None),  # 1: stop
    (15.235, 1.3, (1.5891, 61.25)),
    (6.09, 0.665, None),
    (6.872, 2.0, (1.7552, 27.55)),
    (6.631, 5.677, None),  # 5
    (14.259, 1.919, (1.6192, 63.85)),
    (-12.944, 0.2, None),
    (-43.18, 6.33, (1.497, 81.59)),
    (-6.956, 0.05, None),
    (-7.516, 0.25, (1.7618, 26.61)),  # 10
    (-29.156, 3.439, None),
    (20.835, 1.381, (1.8513, 40.1)),
    (599.901, 1.45, None),
    (10.933, 4.744, (1.734, 51.49)),
    (13.833, 2.271, None),  # 15
    (-10.674, 0.5, (1.8467, 23.79)),
    (-123.659, 0.2, None),
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (7.1097, -7.4369e-04, 1.5427e-05, -2.448e-06, -6.1634e-08, 6.1381e-09, 2.1801e-11, -6.4105e-12, -3.6243e-13, 4.1102e-16),
    7: (1.218, -1.2876e-04, -1.7511e-05, 9.1781e-07, -6.176e-08, -8.2329e-10, 2.0855e-11, 3.982e-12, 1.8157e-14, -1.4529e-14),
    12: (9.2365, 4.9251e-04, 4.6603e-06, 6.8843e-08, 4.9162e-10, -1.3981e-10, 4.3988e-12, 4.2025e-15, -1.814e-15, 4.5558e-17),
    13: (82.396, 7.6077e-04, 1.3807e-05, -1.1166e-07, 6.1183e-09, 6.6475e-11, -1.0447e-12, -1.3425e-13, 3.9939e-16, 1.704e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724242B2/table-17")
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
