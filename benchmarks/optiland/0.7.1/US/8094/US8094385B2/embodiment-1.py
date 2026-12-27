"""US8094385B2/embodiment-1: camera lens, 8 elements, 49.98 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 49.98 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-94.569, 2.0, (1.64769, 33.84)),  # 1
    (50.393, 7.692, None),
    (63.75, 10.162, (1.8042, 46.5)),
    (-100.274, 11.243, None),
    (49.146, 4.224, (1.90366, 31.32)),  # 5
    (108.076, 0.2, None),
    (32.136, 4.834, (1.7725, 49.62)),
    (55.051, 3.03, None),
    (76.559, 1.9, (1.6727, 32.17)),
    (21.711, 7.5, None),  # 10
    (INF, 5.86, None),  # 11: stop
    (-23.151, 1.8, (1.72825, 28.32)),
    (46.466, 8.0, (1.72916, 54.67)),
    (-37.27, 1.007, None),
    (177.747, 5.0, (1.8061, 40.88)),  # 15
    (-45.545, 32.6, None),
    (INF, 2.0, (1.5168, 64.2)),
    (INF, 3.037115, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 2.62946e-06, -3.74929e-09, 1.6403e-11, -2.65065e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8094385B2/embodiment-1")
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
