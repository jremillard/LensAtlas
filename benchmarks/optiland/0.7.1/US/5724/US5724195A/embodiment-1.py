"""US5724195A/embodiment-1: wide-angle lens, 8 elements, 2.88 mm, f/0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.88 / 0.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    14: (0.0, -3.886e-05, -7.6296e-07, 4.8918e-09, -9.4415e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.431, 1.5, (1.7725, 49.6)),  # 1
    (12.48, 13.92, None),
    (49.884, 1.22, (1.83481, 42.7)),
    (7.548, 2.23, None),
    (-25.288, 1.2, (1.80023, 29.2)),  # 5
    (7.403, 4.65, (1.84666, 23.8)),
    (-15.916, 5.94, None),
    (INF, 4.87, None),  # 8: stop
    (55.036, 3.84, (1.7432, 49.3)),
    (-29.471, 2.11, None),  # 10
    (-506.763, 1.2, (1.84666, 23.8)),
    (8.976, 7.0, (1.764, 49)),
    (-31.908, 0.96, None),
    (11.969, 5.7, (1.66625, 55.2)),
    (-46.478, 3.7, None),  # 15
    (INF, 5.7, (1.49782, 66.8)),
    (INF, 0.0029, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5724195A/embodiment-1")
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
