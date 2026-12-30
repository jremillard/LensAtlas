"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 421.533199  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.69482e-09, 1.28696e-13, -2.00847e-17, 2.96244e-21),
    3: (0.0, -5.51632e-11, -5.34445e-17, -2.09735e-21, 2.17365e-26),
    5: (0.0, 6.27931e-09, -2.85097e-13, 3.82388e-16, -1.87678e-19),
    6: (0.0, 5.73585e-12, 6.68044e-17, 2.50251e-21, -1.6808e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 195.113908, None),  # 1
    (2430.13474, -533.860357, "mirror"),
    (894.29705, 851.779609, "mirror"),
    (INF, 271.729305, None),
    (449.09562, -553.918512, "mirror"),  # 5
    (651.0556, 626.912313, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6213610B1/working-example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
