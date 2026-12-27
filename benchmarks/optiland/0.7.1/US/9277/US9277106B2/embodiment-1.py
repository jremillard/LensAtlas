"""US9277106B2/embodiment-1: camera lens, 6 elements, 20.51 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 20.51 / 2.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (236518.2, 0.65, (1.488, 70.44)),  # 1
    (13.68, 2.12, None),
    (22.1, 1.55, (1.773, 49.62)),
    (-46.02, 1.0, None),
    (INF, 3.02, None),  # 5: stop
    (-7.54, 0.76, (1.821, 24.06)),
    (-16.25, 0.63, None),
    (-22.51, 3.86, (1.729, 54.67)),
    (-10.59, 0.2, None),
    (42.68, 3.4, (1.821, 42.71)),  # 10
    (-18.96, 1.67, None),
    (345.16, 0.85, (1.805, 25.46)),
    (19.628, 19.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.6936, -1.6827e-04, -4.7832e-07, -4.2364e-07, 5.6542e-09),
    7: (0.0, 2.3987e-04, 2.2947e-07, -1.9253e-07, 2.7918e-09),
    10: (0.0, -9.9471e-05, 4.3063e-07, 6.9506e-09, -2.2838e-11),
    11: (0.0, -1.5205e-05, -1.611e-07, 8.2102e-09, 1.5459e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9277106B2/embodiment-1")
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
