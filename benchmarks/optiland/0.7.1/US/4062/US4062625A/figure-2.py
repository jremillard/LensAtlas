"""Mirror lens for a copying machine, 191.6 mm F/5, 1:1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 334.5056  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (0.0, -2.920944e-07, 8.424988e-11, -2.455554e-14, -4.689589e-19, -2.034898e-22, -4.575145e-26, 3.638837e-30, -4.823551e-33, 4.574763e-37),
    6: (0.0, -3.274931e-07, 1.556604e-10, -5.175493e-14, -1.120906e-17, -4.257388e-21, -1.85022e-24, 6.496426e-28, -7.784723e-31, -8.208978e-37),
    8: (0.0, -3.274931e-07, 1.556604e-10, -5.175493e-14, -1.120906e-17, -4.257388e-21, -1.85022e-24, 6.496426e-28, -7.784723e-31, -8.208978e-37),
    9: (0.0, -2.920944e-07, 8.424988e-11, -2.455554e-14, -4.689589e-19, -2.034898e-22, -4.575145e-26, 3.638837e-30, -4.823551e-33, 4.574763e-37),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.969, 1.522),  # 1
    (INF, 0.254, None),
    (59.6646, 10.27684, 1.522),
    (160.6804, 0.254, None),
    (64.056006, 8.12038, 1.592),  # 5
    (43.758104, 22.77364, None),
    (-1420.90394, -22.77364, "mirror"),
    (43.758104, -8.12038, 1.592),
    (64.056006, -0.254, None),
    (160.6804, -10.27684, 1.522),  # 10
    (59.6646, -0.254, None),
    (INF, -5.969, 1.522),
    (INF, -334.5055, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4062625A/figure-2")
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
