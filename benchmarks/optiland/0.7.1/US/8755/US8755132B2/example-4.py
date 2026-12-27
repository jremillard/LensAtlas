"""US8755132B2/example-4: wide-angle lens, 6 elements, 12.33 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 12.33 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.591, 0.899, (1.48749, 70.23)),  # 1
    (6.519, 4.991, None),
    (15.485, 9.013, (1.83481, 42.71)),
    (-7.608, 0.499, (1.62588, 35.7)),
    (-187.959, 1.238, None),  # 5
    (INF, 4.429, None),  # 6: stop
    (-8.539, 0.754, (1.75211, 25.05)),
    (20.227, 2.288, (1.72916, 54.68)),
    (-35.708, 0.15, None),
    (34.528, 4.653, (1.85135, 40.1)),  # 10
    (-12.199, 10.441, None),
    (INF, 4.082, (1.51633, 64.14)),
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.1296, -1.0744e-04, 1.5059e-06, -3.9603e-08),
    10: (-30.8806, 6.2454e-07, 2.95e-07, -5.0911e-10),
    11: (-3.974, -1.5444e-04, 1.4347e-06, -1.9333e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8755132B2/example-4")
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
