"""US6560042B2/embodiment-3: camera lens, 9 elements, 31.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 31.8 / 1.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (0.0, 1.983e-05, 2.547e-08, 9.113e-13),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.7, 4.68, (1.72916, 54.7)),  # 1
    (-5402.519, 0.1, None),
    (195.22, 1.67, (1.76182, 26.5)),
    (33.385, 3.13, None),
    (93, 1.3, (1.618, 63.4)),  # 5
    (23.44, 12.29, None),
    (38.68, 5.0, (1.801, 35)),
    (-126.23, 5.46, None),
    (-43.081, 1.9, (1.51742, 52.4)),
    (18.044, 9.39, (1.804, 46.6)),  # 10
    (-72.46, 1.2, None),
    (INF, 6.86, None),  # 12: stop
    (-20.415, 1.6, (1.84666, 23.8)),
    (36.65, 4.74, (1.7275, 40.3)),
    (-48.519, 0.1, None),  # 15
    (1937.471, 4.42, (1.7725, 49.6)),
    (-25.427, 36.9039, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6560042B2/embodiment-3")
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
