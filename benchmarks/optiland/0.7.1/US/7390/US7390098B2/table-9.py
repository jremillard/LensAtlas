"""US7390098B2/table-9: camera lens, 13 elements, 9.674 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent
EPD = 9.674 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (91.906, 3.8, (1.49015, 57.2)),  # 1
    (29.766, 23.277, None),
    (-147.847, 2.0, (1.58913, 61.3)),
    (27.081, 77.284, None),
    (82.032, 3.6, (1.80609, 33.3)),  # 5
    (-616.766, 1.8, None),
    (-53.084, 1.5, (1.6968, 55.5)),
    (35.819, 5.0, (1.64769, 33.8)),
    (-103.75, 0.3, None),
    (33.752, 3.5, (1.62004, 36.3)),  # 10
    (51.33, 5.5, None),
    (INF, 13.728, None),  # 12: stop
    (90.906, 1.5, (1.80609, 33.3)),
    (40.773, 2.0, None),
    (198.916, 4.0, (1.48749, 70.4)),  # 15
    (-53.079, 0.3, None),
    (49.859, 7.5, (1.497, 81.6)),
    (-26.986, 1.5, (1.80609, 33.3)),
    (62.53, 1.0, None),
    (81.403, 4.8, (1.48749, 70.4)),  # 20
    (-90.228, 0.3, None),
    (64.245, 7.7, (1.497, 81.6)),
    (-46.511, 31.0, None),
    (75.5, 5.0, (1.834, 37.3)),
    (INF, 15.48, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-41.15915, 3.78951e-06, -5.39148e-10, -1.49128e-13, 1.34374e-16),
    2: (-0.8196, -4.49233e-06, 8.10351e-09, -7.8177e-12, 1.64759e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7390098B2/table-9")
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
