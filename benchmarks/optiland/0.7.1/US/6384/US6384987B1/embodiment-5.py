"""US6384987B1/embodiment-5: camera lens, 6 elements, 35 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 35 / 2.1

ASPHERES = {  # surface: conic constant, A4, A6, A8
    11: (0.0, -1.36e-05, -2.943e-09, -5.972e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.164, 1.5, (1.52249, 59.8)),  # 1
    (18.754, 15.084, None),
    (28.785, 8.5, (1.7725, 49.6)),
    (-28.785, 1.4, (1.62004, 36.3)),
    (-351.552, 6.436, None),  # 5
    (INF, 7.022, None),  # 6: stop
    (-17.954, 1.3, (1.72825, 28.5)),
    (89.751, 0.252, None),
    (144.336, 4.626, (1.804, 46.6)),
    (-26.316, 0.1, None),  # 10
    (-85.307, 3.187, (1.6691, 55.4)),
    (-27.79, 37.3917, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6384987B1/embodiment-5")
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
