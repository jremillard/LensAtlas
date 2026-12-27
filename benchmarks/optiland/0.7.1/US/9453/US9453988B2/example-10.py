"""US9453988B2/example-10: camera lens, 6 elements, 4.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.7618, 0.80027, (1.58913, 61.1)),  # 1
    (2.7409, 2.54268, None),
    (8.5466, 3.0002, (1.83481, 42.7)),
    (-5.7946, -0.1, None),
    (INF, 1.19089, None),  # 5: stop
    (-4.3427, 0.7, (1.6336, 23.6)),
    (6.2952, 0.40004, None),
    (5.8772, 1.72103, (1.491, 57.6)),
    (-13.2944, 0.22, None),
    (3.7588, 2.4, (1.491, 57.6)),  # 10
    (-10.1934, 0.7, None),
    (-14.7046, 0.7, (1.84666, 23.8)),
    (-98.6031, 0.05, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 3.165, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 1.7387647e-03, -2.6936635e-02, 1.0314801e-02, 8.0652395e-03, -5.3427611e-03, 8.4192896e-04, 0.0, 0.0),
    7: (-1.0, -6.4215337e-03, -2.2108331e-02, 4.4215554e-04, 1.2337135e-02, -5.8089304e-03, 6.9882512e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, 1.3310999e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 8.7386537e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 2.6557595e-03, -1.2984995e-02, 5.906228e-03, -2.319735e-03, 6.114196e-04, -9.008474e-05, 0.0, 0.0),
    11: (0.0, 1.4403434e-02, -1.6569304e-02, 1.1971202e-02, -3.9646144e-03, 4.8708591e-04, -3.154344e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9453988B2/example-10")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
