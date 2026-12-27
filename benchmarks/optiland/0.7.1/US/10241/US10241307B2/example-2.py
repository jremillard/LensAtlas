"""US10241307B2/example-2: telephoto lens, 19 elements, 392.15 mm, f/4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.15 / 4.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (190.113, 12.1, (1.48749, 70.23)),  # 1
    (-1651.724, 2.0, None),
    (66.543, 19.2, (1.43875, 94.66)),
    (316.47, 18.0, None),
    (156.048, 3.4, (1.788, 47.37)),  # 5
    (44.897, 15.0, (1.43875, 94.66)),
    (371.143, 1.25, None),
    (54.09, 9.2, (1.43875, 94.66)),
    (172.719, 3.0, (1.6968, 55.53)),
    (61.309, 24.1, None),  # 10
    (706.435, 6.12, (1.74077, 27.79)),
    (-49.807, 1.7, (1.90366, 31.32)),
    (-290.31, 9.28, None),
    (INF, 17.0, None),  # 14: stop
    (232.314, 2.1, (1.8081, 22.76)),  # 15
    (-95.98, 0.85, (1.83481, 42.73)),
    (38.485, 30.26, None),
    (31.056, 1.0, (1.92286, 20.88)),
    (23.376, 5.0, (1.48749, 70.23)),
    (-119.067, 3.6, None),  # 20
    (165.029, 3.0, (1.8081, 22.76)),
    (-39.727, 0.9, (1.734, 51.47)),
    (22.035, 3.9, None),
    (-43.79, 0.9, (1.755, 52.32)),
    (91.031, 3.3, None),  # 25
    (49.754, 8.0, (1.69895, 30.13)),
    (-34.128, 2.2, (1.92286, 20.88)),
    (-69.617, 0.2, None),
    (58.922, 7.5, (1.738, 32.26)),
    (-34.803, 2.3, (1.94595, 17.98)),  # 30
    (-111.115, 31.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 9.469e-08, -4.18324e-12, 1.5e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-2")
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
