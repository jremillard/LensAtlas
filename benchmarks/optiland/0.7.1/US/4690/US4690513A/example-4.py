"""US4690513A/example-4: camera lens, 16 elements, 36.3 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 36.3 / 3.5

ASPHERES = {  # surface: conic constant, A4, A6, A8
    25: (0.0, 3.47542e-06, -2.65147e-08, -2.38004e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (271.05, 2.0, (1.80518, 25.4)),  # 1
    (58, 7.0, (1.6516, 58.6)),
    (-169.66, 0.1, None),
    (43.51, 4.3, (1.6968, 55.5)),
    (135.45, 0.69, None),  # 5
    (90.9, 1.2, (1.883, 40.8)),
    (18.99, 5.5, None),
    (-34.57, 1.0, (1.883, 40.8)),
    (82, 1.65, None),
    (47.23, 4.36, (1.84666, 23.9)),  # 10
    (-36.75, 0.87, None),
    (-25.35, 1.0, (1.7725, 49.6)),
    (-90.17, 23.35, None),
    (37.74, 3.0, (1.48749, 70.1)),
    (269.82, 0.1, None),  # 15
    (37.17, 3.2, (1.617, 62.8)),
    (223.56, 0.1, None),
    (27.96, 2.9, (1.48749, 70.1)),
    (65.93, 0.1, None),
    (22.92, 4.9, (1.497, 81.6)),  # 20
    (-120.94, 6.67, (1.834, 37.2)),
    (13.73, 2.54, None),
    (24.14, 3.5, (1.58267, 46.4)),
    (-70.61, 1.0, (1.84666, 23.9)),
    (-91.52, 0.28, None),  # 25
    (INF, 3.97, None),  # 26: stop
    (-31.42, 1.2, (1.762, 40.1)),
    (-660.35, 4.5, (1.48749, 70.1)),
    (-24.34, 42.1249, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4690513A/example-4")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
