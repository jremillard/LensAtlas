"""US10156698B2/embodiment-3: wide-angle lens, 6 elements, 2.833 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.833 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.767, 0.975, (1.5, 81.6)),  # 1
    (2.247, 2.65, None),
    (-2.95, 0.651, (1.5, 62.1)),
    (28.246, 0.715, (1.9, 31.3)),
    (-5.469, 0.214, None),  # 5
    (INF, 0.041, None),  # 6: stop
    (5.498, 1.85, (1.64, 60.2)),
    (-2.453, 0.449, (1.7, 30.1)),
    (6.263, -0.006, None),
    (5.051, 1.549, (1.59, 60.7)),  # 10
    (-3.469, 0.5, None),
    (INF, 0.4, (1.52, 54.5)),
    (INF, 3.652, None),
    (INF, 0.4, (1.52, 54.5)),
    (INF, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-8.537, 1.16e-03, 2.67e-04, -1.06e-04, 9.95e-06),
    11: (-2.332, -3.89e-03, 2.69e-04, -2.03e-05, 8.35e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10156698B2/embodiment-3")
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
