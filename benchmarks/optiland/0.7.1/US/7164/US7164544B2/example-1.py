"""US7164544B2/example-1: telephoto lens, 15 elements, 294 mm, f/4.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 294 / 4.14

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (-14.40392, 4.99532e-09, -1.82198e-11, 3.1595e-15, -2.18706e-19),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 3.3, (1.586, 58.6)),  # 1
    (INF, 0.15, None),
    (150.401, 8.04, (1.60311, 60.6)),
    (-313.692, 0.15, None),
    (66.327, 8.15, (1.60311, 60.6)),  # 5
    (201.453, 4.22, (1.63555, 22.7)),
    (-356.398, 0.33, None),
    (-330.18, 3.4, (1.84666, 23.8)),
    (95.662, 0.15, None),
    (48.361, 7.95, (1.48749, 70.2)),  # 10
    (122.204, 4.88, None),
    (48.049, 3.0, (1.7725, 49.6)),
    (33.156, 11.77, None),
    (INF, 4.0, None),  # 14: stop
    (217.377, 2.69, (1.84666, 23.8)),  # 15
    (-291.113, 2.0, (1.883, 40.8)),
    (81.708, 31.54, None),
    (51.063, 1.6, (1.84666, 23.8)),
    (21.417, 6.71, (1.59551, 39.2)),
    (-114.152, 0.15, None),  # 20
    (97.843, 3.58, (1.84666, 23.8)),
    (-57.175, 1.5, (1.7725, 49.6)),
    (25.819, 8.42, None),
    (-34.289, 1.5, (1.7725, 49.6)),
    (-117.034, 0.44, None),  # 25
    (56.461, 11.42, (1.51633, 64.1)),
    (-17.994, 1.8, (1.48749, 70.2)),
    (-70.708, 70.1264, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7164544B2/example-1")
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
