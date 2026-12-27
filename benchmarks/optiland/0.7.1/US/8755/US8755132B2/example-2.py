"""US8755132B2/example-2: camera lens, 6 elements, 20.38 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20.38 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (525.076, 0.821, (1.48749, 70.23)),  # 1
    (10.552, 0.736, None),
    (14.675, 2.914, (1.834, 37.16)),
    (-21.039, 0.675, (1.60342, 38.03)),
    (42.99, 1.55, None),  # 5
    (INF, 4.299, None),  # 6: stop
    (-8.961, 0.986, (1.75211, 25.05)),
    (58.864, 4.569, (1.72916, 54.68)),
    (-10.914, 0.35, None),
    (46.796, 2.709, (1.8061, 40.88)),  # 10
    (-43.958, 19.237, None),
    (INF, 4.082, (1.51633, 64.14)),
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-7.9145, 6.2247e-06, 1.9482e-07, 2.0449e-09),
    11: (-5.5456, 3.5673e-06, 1.2038e-07, 3.2051e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8755132B2/example-2")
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
