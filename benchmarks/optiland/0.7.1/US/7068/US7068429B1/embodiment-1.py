"""US7068429B1/embodiment-1: camera lens, 10 elements, 6.35 mm, f/3.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 6.35 / 3.63

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    15: (-0.1903279, 6.6954749e-05, 2.9300223e-06, 7.4788973e-07, -5.0481388e-09),
    16: (0.0034934, 0.0003732386, 9.4279759e-06, 2.2432608e-07, 1.1208807e-08),
    20: (0.0707123999999999, 0.00010623578, -4.7518657e-06, 1.5313145e-07, 9.5552489e-09),
    21: (-0.4372074, 0.00041474356, -1.1474039e-05, 4.8270807e-07, -1.8943477e-08),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.0148, 0.85, (1.92286, 20.9)),  # 1
    (13.0772, 3.04, None),
    (INF, 11.0, (1.83481, 42.7)),
    (INF, 0.1, None),
    (22.3889, 3.12, (1.72916, 54.7)),  # 5
    (-33.8422, 0.1, None),
    (19.5591, 2.04, (1.72916, 54.7)),
    (34.3361, 1.0, None),
    (-20.6119, 0.65, (1.7725, 49.6)),
    (7.1771, 1.2, None),  # 10
    (-18.0172, 0.61, (1.51742, 52.4)),
    (6.6697, 1.77, (1.84666, 23.8)),
    (36.3807, 9.41, None),
    (INF, 0.5, None),  # 14: stop
    (8.4868, 1.7, (1.50842, 56.4)),  # 15
    (-49.7302, 4.87, None),
    (8.2163, 0.84, (1.92286, 18.9)),
    (5, 2.95, (1.48749, 70.2)),
    (-15.1293, 2.63, None),
    (-22.3944, 1.1, (1.56865, 58.6)),  # 20
    (-1077530.8, 6.92, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.0088, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7068429B1/embodiment-1")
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
