"""US6560042B2/embodiment-2: camera lens, 9 elements, 30.9 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 30.9 / 1.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (0.0, 1.985e-05, 3.239e-08, 4.715e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.098, 4.98, (1.72916, 54.7)),  # 1
    (6866.103, 0.1, None),
    (198.61, 1.67, (1.68893, 31.1)),
    (25.334, 5.03, None),
    (86.361, 1.2, (1.618, 63.4)),  # 5
    (23.386, 10.13, None),
    (34.941, 5.0, (1.801, 35)),
    (-131.56, 5.41, None),
    (-41.702, 1.7, (1.51742, 52.4)),
    (17.768, 9.2, (1.804, 46.6)),  # 10
    (-73.924, 0.7, None),
    (INF, 5.79, None),  # 12: stop
    (-23.632, 1.69, (1.84666, 23.8)),
    (29.795, 5.06, (1.7275, 40.3)),
    (-54.008, 0.1, None),  # 15
    (523.668, 4.1, (1.7725, 49.6)),
    (-27.472, 37.1307, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6560042B2/embodiment-2")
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
