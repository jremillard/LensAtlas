"""US7505214B2/example-4: camera lens, 12 elements, 7.1 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 7.1 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.853, 1.4, (1.84666, 23.9)),  # 1
    (20.369, 1.25, (1.63555, 22.7)),
    (27.638, 4.85, (1.48749, 70.2)),
    (-131.563, 0.2, None),
    (20.796, 3.9, (1.603112, 60.6)),  # 5
    (128.102, 0.79, None),
    (86.379, 0.7, (1.882997, 40.8)),
    (7.061, 2.71, None),
    (-17.32, 0.67, (1.48749, 70.2)),
    (15.281, 0.84, None),  # 10
    (13.459, 1.51, (1.92286, 18.9)),
    (38.725, 19.77, None),
    (11.503, 3.1, (1.6935, 53.2)),
    (-78.793, 1.5, None),
    (INF, 2.5, None),  # 15: stop
    (42.214, 0.6, (1.84666, 23.9)),
    (9.101, 0.55, None),
    (20.281, 2.2, (1.583126, 59.4)),
    (-53.458, 8.31, None),
    (15.695, 2.7, (1.834807, 42.7)),  # 20
    (-15.488, 0.6, (1.84666, 23.9)),
    (-259.494, 2.5, None),
    (INF, 1.12, (1.5, 60)),
    (INF, 0.8, (1.55, 70)),
    (INF, 0.73, None),  # 25
    (INF, 0.56, (1.5, 60)),
    (INF, 5.930812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.129236, -9.15267e-05, -7.44722e-07, -4.48409e-10),
    18: (3.68174, -3.79563e-05, 1.3671e-06, 2.81549e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7505214B2/example-4")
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
