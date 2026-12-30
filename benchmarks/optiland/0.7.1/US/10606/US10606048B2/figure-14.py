"""Microscope for masks of extreme ultraviolet lithography, 3 mirrors, 350x, third design. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.0135  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it
DISTANCE = 724.7161632  # of the object

ASPHERES = {  # surface: K, A4
    1: (-0.13528, 3.7219e-12),
    2: (-1.1024, 2.2366e-07),
    3: (-4.3127, 2.1218e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-469.78806, -384.351949, "mirror"),  # 1
    (71.01885038, 959.6391299, "mirror"),
    (87.21218748, -1126.10514, "mirror"),  # 3
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606048B2/figure-14")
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
out["m"] = magnification(lens)
print(json.dumps(out))
