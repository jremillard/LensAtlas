"""US10241307B2/example-5: telephoto lens, 19 elements, 392.27 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.27 / 4.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (176.41, 11.8, (1.48749, 70.23)),  # 1
    (7536.733, 56.55, None),
    (73.129, 12.8, (1.43875, 94.66)),
    (259.055, 22.5, None),
    (183.06, 3.8, (1.804, 46.58)),  # 5
    (48.554, 11.0, (1.43875, 94.66)),
    (215.281, 1.77, None),
    (81.117, 12.2, (1.43875, 94.66)),
    (-78.333, 3.0, (1.6968, 55.53)),
    (-2742.043, 24.05, None),  # 10
    (19969.113, 8.0, (1.71736, 29.52)),
    (-41.541, 2.7, (1.90366, 31.32)),
    (-123.414, 3.01, None),
    (INF, 19.0, None),  # 14: stop
    (242.169, 2.1, (1.8081, 22.76)),  # 15
    (-188.776, 0.85, (1.804, 46.58)),
    (35.654, 27.73, None),
    (33.489, 1.0, (1.92286, 20.88)),
    (26.971, 5.0, (1.48749, 70.23)),
    (-129.495, 3.6, None),  # 20
    (171.575, 3.0, (1.8081, 22.76)),
    (-47.173, 0.9, (1.6968, 55.53)),
    (21.371, 4.15, None),
    (-37.614, 0.95, (1.6968, 55.53)),
    (100.74, 3.45, None),  # 25
    (46.849, 8.0, (1.738, 32.26)),
    (-35.843, 2.5, (1.92286, 20.88)),
    (-77.161, 0.2, None),
    (71.26, 7.5, (1.738, 32.26)),
    (-29.082, 2.3, (1.92286, 20.88)),  # 30
    (-110.729, 33.91, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.8159e-07, -1.14446e-10, -1.72838e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-5")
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
