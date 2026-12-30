"""Six-mirror lithography system for 13 nm (extreme ultraviolet), 4 times smaller, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 763.115  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.26871e-10, -1.09535e-15, 1.29067e-20, 8.6898e-26),
    2: (0.0, 1.0597e-08, 4.81436e-13, -1.1075e-15, 7.52743e-19),
    3: (0.0, 2.18257e-11, 2.87915e-15, -6.04832e-20, 3.68423e-25),
    4: (0.0, 3.42885e-11, -4.85608e-16, -3.57675e-22, 1.81445e-26),
    5: (0.0, 1.77414e-08, 1.15815e-12, 7.13212e-17, -4.35391e-21),
    6: (0.0, 1.36198e-10, 1.22849e-15, 8.27928e-21, 1.16903e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-489.7687312, -192.0526, "mirror"),  # 1
    (-403.0860266, 432.1152, "mirror"),
    (-2071.251036, -490.5496, "mirror"),
    (985.6392363, 748.3568, "mirror"),
    (281.5814742, -320.699, "mirror"),  # 5
    (386.3614411, 343.0082, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815310A/embodiment-1")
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
print(json.dumps(out))
