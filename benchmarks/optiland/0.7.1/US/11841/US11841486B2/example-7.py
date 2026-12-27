"""US11841486B2/example-7: camera lens, 13 elements, 48.22 mm, f/1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 48.22 / 1.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-204.30501, 2.8, (1.81294, 24.35)),  # 1
    (81.96794, 13.01, None),
    (137.60012, 7.0, (2.1042, 17.02)),
    (-656.31103, 3.75, None),
    (69.54614, 12.0, (1.57265, 62.21)),  # 5
    (267.60481, 0.193, None),
    (88.85695, 9.422, (1.43875, 94.66)),
    (-2937.87944, 0.1, None),
    (96.07701, 5.0, (1.43875, 94.66)),
    (181.83582, 0.1, None),  # 10
    (33.17157, 12.0, (1.883, 39.22)),
    (-374.98026, 1.51, (1.7653, 26.82)),
    (66.58003, 1.5, None),
    (97.44593, 1.5, (1.9672, 17.42)),
    (21.58463, 7.0, None),  # 15
    (INF, 10.1, None),  # 16: stop
    (-22.85203, 1.1, (1.56026, 43.7)),
    (22.46642, 7.4, (1.883, 39.22)),
    (-31.8344, 1.0, None),
    (-30.58326, 1.8, (1.66113, 32.78)),  # 20
    (340.35421, 0.1, None),
    (55.88143, 6.486, (1.81271, 42.14)),
    (-26.2903, 1.21, (1.70642, 29.68)),
    (-49.33676, 14.973, None),
    (INF, 2.85, (1.5168, 64.2)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    20: (0.0, -2.1813953e-05, 5.5899615e-06, 8.3363623e-08, -1.9184059e-07, 1.9586298e-08, 2.8981856e-09, -6.6105638e-10, -1.9888631e-11, 1.0581175e-11, 8.0018964e-15, -9.7926487e-14, 7.505578e-16, 5.339813e-16, -4.299277e-18, -1.5949215e-18, 7.7287369e-21, 2.0144963e-21),
    21: (0.0, 5.6632078e-06, 4.4402595e-06, -4.7071845e-07, 1.598253e-08, 6.7572477e-09, -1.5590421e-09, -1.1726148e-11, 2.4116692e-11, -4.5950671e-13, -1.8648724e-13, 3.8358049e-15, 7.9215688e-16, -7.7662214e-18, -1.7496474e-18, -2.1852378e-20, 1.5557319e-21, 7.8155637e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
