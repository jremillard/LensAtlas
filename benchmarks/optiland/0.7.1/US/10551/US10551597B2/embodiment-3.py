"""US10551597B2/embodiment-3: camera lens, 6 elements, 6.02 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.02 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.65, 1.002, (1.54, 69)),  # 1
    (3.36, 4.001, None),
    (-3.6, 1.879, (1.92, 32)),
    (-4.89, 0.101, None),
    (INF, 0.093, None),  # 5: stop
    (12.43, 1.645, (1.53, 76)),
    (-9.72, 0.982, None),
    (5.88, 2.457, (1.79, 60)),
    (12.34, 0.424, (1.93, 20)),
    (4.15, 0.848, None),  # 10
    (6.79, 2.8, (1.69, 54)),
    (-50.74, 3.569, None),
    (INF, 0.8, (1.52, 54.5)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.215, -3.973e-04, -2.314e-05, -1.254e-05, 3.389e-07),
    12: (-170.0, 6.884e-06, -1.018e-04, -2.688e-06, -2.03e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551597B2/embodiment-3")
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
