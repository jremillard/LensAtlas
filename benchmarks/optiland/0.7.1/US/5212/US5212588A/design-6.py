"""Two-mirror lithography system for 193 nm, 3.3 times smaller, NA 0.3. Optiland 0.7.1.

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
DISTANCE = 2181.511134  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0112195272, -4.3782954e-11, -5.3282998e-17, -2.6252808e-23),
    2: (-0.1066135045, -4.3876219e-12, -4.0585805e-18, -3.6094611e-24),
    3: (-1.0112195272, -4.3782954e-11, -5.3282998e-17, -2.6252808e-23),
    4: (-0.1066135045, -4.3876219e-12, -4.0585805e-18, -3.6094611e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1764.53736, -917.308729, "mirror"),  # 1
    (1780.03913, 917.308729, "mirror"),
    (1764.53736, -917.308729, "mirror"),
    (1780.03913, 1115.459595, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5212588A/design-6")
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
