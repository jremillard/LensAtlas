"""Two-mirror lithography system for 13 nm, 3.3 times smaller, NA 0.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 2112.445332  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (-1.0792218744, -4.4886622e-11, -5.8712169e-17),
    2: (-0.1200042943, -4.4502823e-12, -4.7581115e-18),
    3: (-1.0792218744, -4.4886622e-11, -5.8712169e-17),
    4: (-0.1200042943, -4.4502823e-12, -4.7581115e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1777.57409, -913.342638, "mirror"),  # 1
    (1779.26774, 913.342638, "mirror"),
    (1777.57409, -913.342683, "mirror"),
    (1779.26774, 1116.395075, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5212588A/design-1")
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = None  # this program cannot calculate it
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
