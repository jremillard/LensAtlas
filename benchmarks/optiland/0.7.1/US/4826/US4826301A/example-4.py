"""US4826301A/example-4: telephoto lens, 7 elements, 135 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 135 / 3.4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, -5.88e-07, -1.588e-10, -2.038e-12, 2.54e-16),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.67, 9.0, (1.62299, 58.2)),  # 1
    (-2495.01, 0.15, None),
    (92.46, 5.5, (1.62299, 60.7)),
    (-376.32, 1.71, None),
    (-195.53, 2.2, (1.80518, 25.4)),  # 5
    (133.01, 0.8, None),
    (30.44, 2.6, (1.58313, 59.4)),
    (26.23, 17.57, None),
    (INF, 6.0, None),  # 9: stop
    (-93.04, 2.7, (1.7552, 27.5)),  # 10
    (-42.03, 1.39, (1.54072, 47.2)),
    (38.39, 19.8, None),
    (92.51, 5.3, (1.48749, 70.2)),
    (-68.92, 59.577, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4826301A/example-4")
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
