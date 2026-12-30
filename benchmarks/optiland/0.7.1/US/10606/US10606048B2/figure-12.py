"""Microscope for masks of extreme ultraviolet lithography, 3 mirrors, 350x, second design. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.0135  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it
DISTANCE = 724.7161632  # of the object

ASPHERES = {  # surface: K, A4
    1: (-0.13703, 9.7519e-13),
    2: (-1.5014, 3.1711e-07),
    3: (-9.1238, 1.0284e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-470.618831, -386.944702, "mirror"),  # 1
    (74.15451386, 962.2282986, "mirror"),
    (89.29603749, -1199.98299, "mirror"),  # 3
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10606048B2/figure-12")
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
