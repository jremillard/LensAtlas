"""US9817217B2/example-2: camera lens, 5 elements, 5.52 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.52 / 1.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (-29.642, 0.8, (1.51633, 64.14)),  # 1
    (4.197, 0.29, None),
    (5.97, 1.49, (1.92286, 18.9)),
    (22.816, 0.17, None),
    (INF, 1.18, None),  # 5: stop
    (-4.278, 1.71, (1.89286, 20.36)),
    (17.795, 2.3, (1.804, 46.58)),
    (-5.697, 0.15, None),
    (7.285, 2.95, (1.61881, 63.85)),
    (-12.62, 1.0, None),  # 10
    (INF, 0.3, (1.54437, 70.71)),
    (INF, 5.25, None),
    (INF, 0.4, (1.5068, 46.07)),
    (INF, 1.002014, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.06384, -6.02437e-04, -2.72886e-06, -1.94106e-08, -1.02174e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9817217B2/example-2")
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
